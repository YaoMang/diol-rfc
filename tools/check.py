# SPDX-License-Identifier: MIT
"""Check exact DIOL 0.1 draft labels and compare minimum requirements. See docs/audit.md for assumptions."""
import argparse
import csv
import sys
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement as pairs, product
from typing import NamedTuple


PREFIX = "DIOL-0.1-"
DATA = ("BY", "BY-NC", "BY-SA", "BY-NC-SA", "BY-ND", "BY-NC-ND")
SCENARIOS = ("training", "fusion", "distribution")


class Rule(NamedTuple):
    text: str
    level: int
    recursive: bool
    commercial: str  # either, full or nc


def axis(prefix, levels):
    yield Rule(prefix + "-0", 0, False, "either")
    for i, label in enumerate(levels, 1):
        for suffix in ("", "-NC", "-RC", "-RC-NC"):
            recursive = "RC" in suffix
            # Both axes leave commercial scope open unless RC or NC fixes it.
            commercial = "full" if recursive else "either"
            if "NC" in suffix:
                commercial = "nc"
            yield Rule(f"{prefix}-{label}{suffix}", i, recursive, commercial)


M = tuple(axis("M", ("BY", "BY-OW", "BY-SOW")))
O = tuple(axis("O", ("BY", "BY-TR", "BY-STR")))


class Source(NamedTuple):
    data: str
    model: Rule
    output: Rule

    def label(self):
        if self.data in ("0", "NoAI"):
            if self.model.level or self.output.level:
                raise ValueError("Standalone endpoints cannot have M or O terms")
            return PREFIX + self.data
        return f"{PREFIX}{self.data}-{self.model.text}-{self.output.text}"


SOURCES = [Source(d, M[0], O[0]) for d in ("0", "NoAI")]
SOURCES.extend(Source(*parts) for parts in product(DATA, M, O))

BY_LABEL = {s.label(): s for s in SOURCES}
BY_OUTPUT = {o.text: o for o in O}


def parse(label):
    """Accept only a complete canonical identifier for this draft."""
    if label not in BY_LABEL:
        raise ValueError(f"Unknown or noncanonical DIOL 0.1 identifier: {label!r}")
    return BY_LABEL[label]


@cache
def merge(x, y):
    """Minimum single standard profile. None denotes a commercial conflict."""
    if x is None or y is None:
        return None
    if x.text[0] != y.text[0]:
        raise ValueError("Merge M and O separately")
    if x.commercial != y.commercial and "either" not in (x.commercial, y.commercial):
        return None
    commercial = y.commercial if x.commercial == "either" else x.commercial
    level = max(x.level, y.level)
    rc = x.recursive or y.recursive
    choices = M if x.text.startswith("M-") else O
    return next(t for t in choices if t[1:] == (level, rc, commercial))


def raised(x, y, result):
    return result.recursive and not any(t.recursive and t.level == result.level
                                        for t in (x, y))


@cache
def data_result(a, b, scenario):
    """Distribution tests a paid bundle of intact inputs, fusion a new dataset."""
    nc = "NC" in a or "NC" in b
    if scenario == "distribution":
        # NoAI concerns training only. Neither endpoint grants distribution rights.
        return "NC" if nc else "keep-originals"
    if "NoAI" in (a, b):
        return "NoAI"
    if scenario == "training":
        return ""
    if "ND" in a or "ND" in b:
        return "ND"
    if nc and "BY-SA" in (a, b):
        return "data-conflict"
    if a == b == "0":
        return "0"
    return "BY" + ("-NC" if nc else "") + ("-SA" if "SA" in a or "SA" in b else "")


def evaluate(a, b, scenario):
    if scenario not in SCENARIOS:
        raise ValueError(f"Unknown scenario: {scenario}")
    data = data_result(a.data, b.data, scenario)
    if scenario == "distribution":
        return ("NC", "") if data == "NC" else ("direct", data)
    if data in ("NoAI", "ND", "data-conflict"):
        return data, ""
    m = merge(a.model, b.model)
    o = merge(a.output, b.output)
    if not m or not o:
        return ("M+O" if not m and not o else "M" if not m else "O"), ""
    up = raised(a.model, b.model, m) or raised(a.output, b.output, o)
    # An M-RC on only one source can carry extra O terms into derivatives.
    if m.recursive:
        separate = merge(Profile(a.model, a.output).weights().output,
                         Profile(b.model, b.output).weights().output)
        up = up or separate != o
    candidate = Source(data, m, o).label() if data else f"{m.text}-{o.text}"
    return ("upgrade" if up else "direct"), candidate


def check_axis(rules):
    # Independently search all common upper bounds, including commercial scope.
    def covers(r, x):
        return (r.level >= x.level and (r.recursive or not x.recursive)
                and (x.commercial == "either" or r.commercial == x.commercial))

    for x, y in product(rules, repeat=2):
        valid = [r for r in rules if covers(r, x) and covers(r, y)]
        best = [r for r in valid if all(covers(other, r) for other in valid)]
        expected = [merge(x, y)] if merge(x, y) is not None else []
        if best != expected or bool(valid) != bool(best):
            raise ValueError((x, y, best))
        if merge(x, x) != x or merge(x, y) != merge(y, x):
            raise ValueError((x, y))
        for z in rules:
            if merge(merge(x, y), z) != merge(x, merge(y, z)):
                raise ValueError((x, y, z))


def carry(o):
    return o if o.recursive else O[0]


def next_data(output):
    """Minimal batch declaration, conditional on authorization to use the samples."""
    if not output.level:
        return None
    data = "BY-NC" if output.commercial == "nc" else "BY"
    return Source(data, M[0], carry(output))


def batch_conflict(output, batch):
    """Check a proposed training batch against one generator's actual O floor."""
    if batch.data == "NoAI":
        return "NoAI"
    if not output.level:
        return None
    if batch.data == "0":
        return "DATA-BY"
    if output.commercial == "nc" and "NC" not in batch.data:
        return "missing DATA-NC"
    if output.commercial == "full" and "NC" in batch.data:
        return "incompatible DATA-NC"
    if merge(carry(output), batch.output) != batch.output:
        return "recursive O"
    return None


class Profile(NamedTuple):
    """M/O obligations only. Direct credits and actual terms are checked separately."""
    model: Rule
    output: Rule

    def label(self):
        return f"{self.model.text}-{self.output.text}"

    def weights(self):
        """W: obligations for an authorized derivative released or served."""
        if self.model.recursive:
            return self
        return Profile(M[0], carry(self.output))

    def samples(self):
        """T: obligations for a student trained only on authorized outputs."""
        return Profile(M[0], carry(self.output))

    def join(self, other):
        m = merge(self.model, other.model)
        o = merge(self.output, other.output)
        return Profile(m, o) if m and o else None


def show_paths(source):
    if source.data == "NoAI":
        raise ValueError("NoAI does not authorize training")
    p = Profile(source.model, source.output)
    print("Conditional recursive floors only. Retain direct credits and actual terms.")
    print("W (weight derivative):", p.weights().label())
    batch = next_data(p.output)
    print("Synthetic batch:", batch.label() if batch else "no O floor")
    print("T (output training):", p.samples().label())
    print("W then T:", p.weights().samples().label())
    print("T then W:", p.samples().weights().label())
    if p.model.level:
        print("A direct weight derivative must credit its parent model.")
    if p.output.level < 2:
        print("No guaranteed training right over outputs. Check actual authorization.")


def audit():
    names = {s.label() for s in SOURCES}
    if (len(M), len(O), len(SOURCES), len(names)) != (13, 13, 1016, 1016):
        raise ValueError("Unexpected number of identifiers")
    check_axis(M)
    check_axis(O)
    compatible = different = 0
    for x, y in pairs(O, 2):
        joint = merge(x, y)
        if joint:
            compatible += 1
            different += carry(joint) != merge(carry(x), carry(y))
    if (compatible, different) != (73, 9):
        raise ValueError((compatible, different))
    print(f"Merge before vs after output projection: {different} differences among {compatible} compatible pairs")
    columns = ("direct", "upgrade", "NoAI", "NC", "ND", "data-conflict", "M", "O", "M+O")
    print("scenario", *columns, "total")
    for mode in SCENARIOS:
        counts = Counter()
        for a, b in pairs(SOURCES, 2):
            status, result = evaluate(a, b, mode)
            if result and mode == "fusion" and result not in names:
                raise ValueError(result)
            counts[status] += 1
        print(mode, *(counts[c] for c in columns), sum(counts.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--export", choices=("labels", *SCENARIOS))
    actions.add_argument("--validate", metavar="ID", help="Check an exact draft identifier")
    actions.add_argument("--next-data", metavar="O", choices=tuple(BY_OUTPUT),
                         help="Show a minimum example for an authorized batch. The curator chooses compatible terms.")
    actions.add_argument("--check-batch", nargs=2, metavar=("O", "ID"),
                         help="Check an authorized training batch against a generator's O floor")
    actions.add_argument("--paths", metavar="ID",
                         help="Show W and T recursive floors assuming minimum commitments")
    actions.add_argument("--pair", nargs=2, metavar=("A", "B"),
                         help="Compare two draft identifiers, requires --scenario")
    parser.add_argument("--scenario", choices=SCENARIOS,
                        help="training: joint M/O at delivery; fusion: adapted training dataset; "
                             "distribution: DATA-NC check for sale of unchanged inputs")
    parser.add_argument("--file", help="New CSV file. Existing files are not overwritten.")
    args = parser.parse_args()
    if bool(args.export) != bool(args.file):
        parser.error("Use --export and --file together")
    if bool(args.pair) != bool(args.scenario):
        parser.error("Use --pair and --scenario together")
    try:
        if args.validate is not None:
            print(parse(args.validate).label())
            return
        if args.next_data:
            floor = next_data(BY_OUTPUT[args.next_data])
            if floor:
                print("Minimum example only. The curator chooses compatible terms.", file=sys.stderr)
                if BY_OUTPUT[args.next_data].level == 1:
                    print("Training permission is not guaranteed. Check actual terms.", file=sys.stderr)
            print(floor.label() if floor else "No O requirement. Check actual terms.")
            return
        if args.check_batch:
            policy, label = args.check_batch
            if policy not in BY_OUTPUT:
                raise ValueError(f"Unknown output policy: {policy}")
            conflict = batch_conflict(BY_OUTPUT[policy], parse(label))
            print("O floor only. Check training permission, credits and actual terms separately.",
                  file=sys.stderr)
            if conflict:
                print("blocked", conflict)
                raise SystemExit(1)
            print("compatible")
            return
        if args.paths is not None:
            show_paths(parse(args.paths))
            return
        if args.pair:
            a, b = map(parse, args.pair)
            status, candidate = evaluate(a, b, args.scenario)
            if args.scenario == "distribution":
                print("Paid distribution of unchanged inputs only. Check distribution rights separately.",
                      file=sys.stderr)
            elif args.scenario == "training":
                print("M/O at delivery only. Check model use and output terms separately.", file=sys.stderr)
            elif args.scenario == "fusion":
                print("Check each generator's O policy separately for synthetic inputs.", file=sys.stderr)
            print(status, candidate or "blocked")
            if not candidate:
                raise SystemExit(1)
            return
    except ValueError as error:
        parser.error(str(error))
    if not args.export:
        audit()
        return
    try:
        out = open(args.file, "x", encoding="utf-8-sig", newline="")
    except FileExistsError:
        parser.error(f"Output file already exists: {args.file}")
    with out:
        writer = csv.writer(out)
        if args.export == "labels":
            writer.writerow(["identifier"])
            writer.writerows((s.label(),) for s in SOURCES)
        else:
            writer.writerow(["source_a", "source_b", "status", "candidate"])
            for a, b in pairs(SOURCES, 2):
                writer.writerow([a.label(), b.label(), *evaluate(a, b, args.export)])


if __name__ == "__main__":
    main()
