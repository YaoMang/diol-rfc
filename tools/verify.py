# SPDX-License-Identifier: MIT
"""Exhaustive checks for the DIOL 0.1 draft. Run python tools/verify.py."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement as pairs, product

import check as d


def require(ok, *info):
    if not ok:
        raise ValueError(info)


def covers(candidate, floor):
    """Independent token-based interpretation of the published grammar."""
    def rights(rule):
        tokens = rule.text.split("-")
        features = set(tokens[1:]) - {"0", "NC"}
        if "SOW" in features:
            features.add("OW")
        if "STR" in features:
            features.add("TR")
        if "NC" in tokens:
            features.add("noncommercial")
        elif "RC" in tokens:
            features.add("commercial")
        return features

    return rights(candidate) >= rights(floor)


@cache
def least(x, y):
    # Search the whole axis, without using merge() or the rule's numeric level.
    axis = d.M if x.text.startswith("M-") else d.O
    options = [r for r in axis if covers(r, x) and covers(r, y)]
    minima = [r for r in options if all(covers(s, r) for s in options)]
    require(len(minima) == int(bool(options)), "least", x, y, options)
    return minima[0] if minima else None


@cache
def data_floor(a, b, mode):
    nc = any(x in {"BY-NC", "BY-NC-SA", "BY-NC-ND"} for x in (a, b))
    if mode == "distribution":
        return "NC" if nc else "keep-originals"
    if "NoAI" in (a, b):
        return "NoAI"
    if mode == "training":
        return ""
    if any(x.endswith("-ND") for x in (a, b)):
        return "ND"
    required = {x for x in (a, b) if x.endswith("-SA")}
    if len(required) > 1 or (nc and "BY-SA" in required):
        return "data-conflict"
    if required:
        return next(iter(required))
    if a == b == "0":
        return "0"
    return "BY-NC" if nc else "BY"


@cache
def reference(x, y):
    m, o = least(x.model, y.model), least(x.output, y.output)
    if not m or not o:
        return ("M+O" if not (m or o) else "M" if not m else "O"), None
    combined = d.Profile(m, o)
    # Compare the combined recursive promises with the separately inherited ones.
    inherited_m = least(*(p.model if "-RC" in p.model.text else d.M[0] for p in (x, y)))
    inherited_o = least(*(p.output if "-RC" in p.label() else d.O[0] for p in (x, y)))
    student_o = least(*(p.output if "-RC" in p.output.text else d.O[0] for p in (x, y)))
    up = ("-RC" in m.text and (inherited_m != m or inherited_o != o)
          or "-RC" in o.text and student_o != o)
    return "upgrade" if up else "direct", combined


def verify_pairs():
    profiles = {s: d.Profile(s.model, s.output) for s in d.SOURCES}
    counts = {mode: Counter() for mode in d.SCENARIOS}
    fusion = Counter()
    for a, b in pairs(d.SOURCES, 2):
        state, floor = reference(profiles[a], profiles[b])
        for mode in d.SCENARIOS:
            data = data_floor(a.data, b.data, mode)
            if data in {"NoAI", "NC", "ND", "data-conflict"}:
                expected = (data, "")
            elif mode == "distribution":
                expected = ("direct", "keep-originals")
            elif floor is None:
                expected = (state, "")
            elif mode == "fusion":
                expected = (state, d.Source(data, *floor).label())
            else:
                expected = (state, floor.label())
            result = d.evaluate(a, b, mode)
            require(result == expected == d.evaluate(b, a, mode), a, b, mode, result, expected)
            counts[mode][result[0]] += 1
            if mode != "fusion" or not result[1]:
                continue
            fused = d.parse(result[1])
            for item in (a, b):
                if item.data.endswith("-SA"):
                    require(fused.data == item.data, "SA", item, fused)
            # A prior merge can change 'upgrade' but must preserve the M/O floor.
            zero = d.parse(d.PREFIX + "0")
            direct = d.evaluate(a, b, "training")
            via = d.evaluate(fused, zero, "training")
            require(direct[1] and direct[1] == via[1], "training", a, b, direct, via)
            fusion["training"] += 1
            # Check DATA-NC separately on an unchanged copy of the fused result.
            original_sale = d.evaluate(a, b, "distribution")
            fused_sale = d.evaluate(fused, zero, "distribution")
            require(original_sale == fused_sale, "distribution", a, b, original_sale, fused_sale)
            fusion["NC" if fused_sale[0] == "NC" else "no DATA-NC"] += 1
    for mode, totals in counts.items():
        require(sum(totals.values()) == 516636, mode, totals)
        print(mode, dict(totals))
    require(fusion == Counter({"training": 107149, "NC": 71263, "no DATA-NC": 35886}),
            "fusion totals", fusion)
    print("Fusion equivalence:", dict(fusion))


def verify_axes_and_batches():
    # Corresponding levels must give identical suffixes and conflict decisions.
    peers = dict(zip(d.M, d.O))
    peers[None] = None
    for a, b in product(d.M, repeat=2):
        require(peers[d.merge(a, b)] == d.merge(peers[a], peers[b]), "axis symmetry", a, b)
    allowed = 0
    for out, batch in product(d.O, d.SOURCES):
        terms = set(out.text.split("-"))
        data = set(batch.data.split("-"))
        expected = ("NoAI" not in data
                    and ("BY" not in terms or "BY" in data)
                    and ("NC" not in terms or "NC" in data)
                    and ("RC" not in terms or
                         (("NC" in terms) == ("NC" in data) and covers(batch.output, out))))
        require((d.batch_conflict(out, batch) is None) == expected, "batch floor", out, batch)
        allowed += expected
    print("Axis symmetry:", len(d.M)**2, "pairs. Batch floors:", allowed, "of",
          len(d.O) * len(d.SOURCES), "compatible.")


def verify_profiles():
    profiles = [d.Profile(*p) for p in product(d.M, d.O)]
    require(len(profiles) == 169, "profiles")
    joint = {a: {b: a.join(b) for b in profiles} for a in profiles}
    joint[None] = {p: None for p in profiles}
    for a in profiles:
        joint[a][None] = None
        w, t = a.weights(), a.samples()
        expected_t = d.Profile(d.M[0], a.output if "-RC" in a.output.text else d.O[0])
        require(t == expected_t and w == (a if "-RC" in a.model.text else expected_t),
                "projection", a)
        require(w.weights() == w and t.samples() == t and w.join(t) == w, "closure", a)
        require(w.samples() == t.weights() == t, "mixed paths", a)
        batch = d.next_data(a.output)
        if batch:
            require(d.parse(batch.label()) == batch and profiles[0].join(
                d.Profile(batch.model, batch.output)) == t, "batch", a)
        require(joint[a][a] == a, "idempotence", a)
        for b in profiles:
            ab = joint[a][b]
            require(ab == joint[b][a], "commutativity", a, b)
            for c in profiles:
                if joint[ab][c] != joint[a][joint[b][c]]:
                    raise ValueError(("associativity", a, b, c))
    print("W/T identities:", len(profiles), "profiles. Associativity:", len(profiles)**3, "triples.")
    stats = Counter()
    for a, b in pairs(profiles, 2):
        p = joint[a][b]
        if p is None:
            continue
        stats["compatible"] += 1
        w = a.weights().join(b.weights())
        t = a.samples().join(b.samples())
        require(w and t and w.join(p.weights()) == p.weights()
                and t.join(p.samples()) == p.samples(), "monotonicity", a, b)
        stats["stronger W"] += w != p.weights()
        stats["stronger T"] += t != p.samples()
        stats["stronger either"] += w != p.weights() or t != p.samples()
    print("Merge vs project:", dict(stats))
    for first, second in (("weights", "weights"), ("weights", "samples"), ("samples", "samples")):
        tally = Counter()
        for a, b in product(profiles, repeat=2):
            x, y = getattr(a, first)(), getattr(b, second)()
            state, ref = reference(x, y)
            require(x.join(y) == ref, "two sources", x, y)
            tally["compatible" if ref else state] += 1
        print(first, second, dict(tally))


def verify_fusion_grouping():
    # DATA and the two model axes are independent. A blocked plan stays blocked.
    def combine(x, y):
        if x is None or y is None:
            return None
        result = d.data_result(x, y, "fusion")
        return result if result in d.DATA or result == "0" else None

    tags = ("0", "NoAI", *d.DATA)
    for a, b, c in product(tags, repeat=3):
        require(combine(combine(a, b), c) == combine(a, combine(b, c)), "DATA", a, b, c)
    print("DATA fusion grouping:", len(tags)**3, "triples.")


if __name__ == "__main__":
    verify_axes_and_batches()
    verify_profiles()
    verify_fusion_grouping()
    verify_pairs()
