# SPDX-License-Identifier: MIT
"""Run with python -m unittest discover -s tools from the repository root."""
import csv
import re
import subprocess
import sys
import tempfile
import unittest
from itertools import product
from pathlib import Path

import check as diol

ROOT = Path(__file__).resolve().parents[1]


def source(data="BY", m="0", o="0"):
    return diol.parse(f"DIOL-0.1-{data}-M-{m}-O-{o}")


class DraftTests(unittest.TestCase):
    def test_exact_identifiers(self):
        self.assertEqual(len(diol.BY_LABEL), 1016)
        for s in diol.SOURCES:
            self.assertEqual(diol.parse(s.label()), s)
        for value in ("DIOL-0", "DIOL-0.1-BY", "DIOL-0.1-0-M-0-O-0",
                      "DIOL-0.1-NoAI-M-OW-O-0", "DIOL-1.0-0", "DIOL-latest-0",
                      "DIOL-0.1-or-later-0", "DIOL-modified/example",
                      "DIOL-0.1-BY-SA-NC-M-0-O-0", "DIOL-0.1-BY-ND-SA-M-0-O-0",
                      "DIOL-0.1-BY-M-OW-RC-C0-O-0", "DIOL-0.1-BY-M-0-O-BY-TR-C0-RC",
                      "DIOL-0.1-BY-M-OW-SA-O-0", "DIOL-0.1-BY-M-0-RC-O-0",
                      "DIOL-0.1-BY-M-BY-OW-C0-O-0", "DIOL-0.1-BY-M-0-O-BY-STR-C0",
                      "DIOL-0.1-BY-M-OW-O-0", "DIOL-0.1-BY-M-SOW-RC-O-0",
                      "diol-0.1-0", "DIOL-0.1-0\n", "DIOL-0.1-0-extra"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                diol.parse(value)

    def test_documented_declarations(self):
        # Validate literal declarations, excluding prose, templates and counterexamples.
        for path in (ROOT / "docs" / "examples.md", ROOT / "docs" / "guide.md",
                     ROOT / "docs" / "design.md", ROOT / "docs" / "spec.md"):
            document = path.read_text(encoding="utf-8")
            for value in re.findall(r"^\s*license: (\S+)", document, re.MULTILINE):
                with self.subTest(path=path, value=value):
                    diol.parse(value)
            for row in document.splitlines():
                if not row.startswith("| `O-BY") or "| `DIOL-" not in row:
                    continue
                values = re.findall(r"`([^`]+)`", row)
                for policy in values[:-1]:
                    actual = diol.next_data(diol.BY_OUTPUT[policy])
                    self.assertEqual(actual.label(), values[-1])

    def test_minimum_example_is_not_permission(self):
        for policy in ("O-BY", "O-BY-TR", "O-BY-STR"):
            result = subprocess.run([sys.executable, diol.__file__, "--next-data", policy],
                                    capture_output=True, text=True, check=True)
            self.assertEqual(result.stdout.strip(), source().label())
            self.assertIn("Minimum example", result.stderr)
            self.assertEqual("not guaranteed" in result.stderr, policy == "O-BY")

    def test_cli(self):
        def run(*args, code=0):
            result = subprocess.run([sys.executable, diol.__file__, *args],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, code, result.stderr)
            return result.stdout.strip()

        run("--validate", "DIOL-0.1-0")
        paths = run("--paths", source(o="BY-STR-RC").label())
        self.assertIn("W (weight derivative): M-0-O-BY-STR-RC", paths)
        self.assertIn("T then W: M-0-O-BY-STR-RC", paths)
        run("--paths", "DIOL-0.1-NoAI", code=2)
        run("--validate", "DIOL-modified/Example", code=2)
        run("--next-data", "O-BY-C0", code=2)
        batch = source("BY-NC", o="BY-RC").label()
        self.assertEqual(run("--check-batch", "O-BY", batch), "compatible")
        self.assertEqual(run("--check-batch", "O-BY-RC", batch, code=1),
                         "blocked incompatible DATA-NC")
        run("--check-batch", "O-BY-C0", batch, code=2)
        self.assertEqual(run("--next-data", "O-BY-TR"), source().label())
        run("--pair", source().label(), "DIOL-0.1-NoAI", "--scenario", "fusion", code=1)
        nc = source("BY-NC").label()
        self.assertEqual(run("--pair", nc, source().label(), "--scenario", "training"),
                         "direct M-0-O-0")
        self.assertEqual(run("--pair", nc, source().label(), "--scenario", "distribution", code=1),
                         "NC blocked")
        for old_mode in ("commercial", "noncommercial"):
            run("--pair", nc, source().label(), "--scenario", old_mode, code=2)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "labels.csv"
            run("--export", "labels", "--file", str(path))
            run("--export", "labels", "--file", str(path), code=2)
            with path.open(encoding="utf-8-sig", newline="") as data:
                rows = list(csv.reader(data))
            self.assertEqual(rows, [["identifier"]] + [[s.label()] for s in diol.SOURCES])

    def test_output_to_data(self):
        self.assertIsNone(diol.next_data(diol.O[0]))
        for base, suffix in product(("BY", "BY-TR", "BY-STR"),
                                    ("", "-NC", "-RC", "-RC-NC")):
            actual = diol.BY_OUTPUT["O-" + base + suffix]
            expected = source("BY-NC" if suffix.endswith("-NC") else "BY",
                              o=base + suffix if "-RC" in suffix else "0")
            self.assertEqual(diol.next_data(actual), expected)

    def test_weight_and_output_paths(self):
        a, b = source(m="BY-OW-RC", o="BY-RC"), source(m="BY-SOW", o="BY-TR")
        self.assertEqual(diol.evaluate(a, b, "training"),
                         ("upgrade", "M-BY-SOW-RC-O-BY-TR-RC"))
        joint = diol.next_data(diol.merge(a.output, b.output))
        self.assertEqual(joint, source(o="BY-TR-RC"))
        separate = diol.merge(diol.carry(a.output), diol.carry(b.output))
        self.assertEqual(separate.text, "O-BY-RC")
        with self.assertRaises(ValueError):
            diol.merge(a.model, b.output)

    def test_commercial_suffix_matrix(self):
        suffixes = ("", "-NC", "-RC", "-RC-NC")
        expected = (("", "-NC", "-RC", "-RC-NC"),
                    ("-NC", "-NC", None, "-RC-NC"),
                    ("-RC", None, "-RC", None),
                    ("-RC-NC", "-RC-NC", None, "-RC-NC"))
        for axis, levels in ((diol.M, ("M-BY", "M-BY-OW", "M-BY-SOW")),
                             (diol.O, ("O-BY", "O-BY-TR", "O-BY-STR"))):
            rules = {r.text: r for r in axis}
            for a, b, i, j in product(range(3), range(3), range(4), range(4)):
                x, y = rules[levels[a] + suffixes[i]], rules[levels[b] + suffixes[j]]
                suffix = expected[i][j]
                result = rules[levels[max(a, b)] + suffix] if suffix is not None else None
                self.assertEqual(diol.merge(x, y), result, (x, y))

    def test_batch_floor_depends_on_generator(self):
        def check(policy, batch):
            return diol.batch_conflict(diol.BY_OUTPUT[policy], batch)

        batch = source("BY-NC", m="BY-NC", o="BY-STR-RC")
        self.assertIsNone(check("O-BY-TR", batch))
        self.assertEqual(check("O-BY-RC", batch), "incompatible DATA-NC")
        self.assertIsNone(check("O-BY-RC", source(m="BY-NC", o="BY-TR-RC")))
        self.assertEqual(check("O-BY-RC", source(o="BY-STR")), "recursive O")
        self.assertEqual(check("O-BY-RC", source(o="BY-RC-NC")), "recursive O")
        self.assertEqual(check("O-BY-TR-NC", source()), "missing DATA-NC")
        self.assertIsNone(check("O-BY-TR-NC", source("BY-NC")))
        self.assertIsNone(check("O-BY-RC-NC", source("BY-NC", o="BY-STR-RC-NC")))

    def test_separate_commercial_scopes(self):
        a = source(m="BY-SOW-NC", o="BY-STR")
        self.assertEqual(diol.next_data(a.output), source())
        b = source(m="BY-OW", o="BY-TR")
        self.assertEqual(diol.evaluate(a, b, "training"),
                         ("direct", "M-BY-SOW-NC-O-BY-STR"))
        self.assertEqual(diol.evaluate(a, source(m="BY-OW-RC", o="BY-NC"),
                                       "training"), ("M", ""))
        self.assertEqual(diol.evaluate(source(m="BY-SOW"), source(m="BY-OW-RC-NC"),
                                       "training"), ("upgrade", "M-BY-SOW-RC-NC-O-0"))

    def test_sa_preserves_data_only(self):
        a = source("BY-SA", "BY-OW", "BY-STR")
        b = source("BY-SA", "BY-SOW-RC", "BY-TR")
        c = source("BY-SA", "BY-SOW-RC", "BY-STR")
        self.assertEqual(diol.evaluate(a, b, "fusion"), ("upgrade", c.label()))
        self.assertEqual(diol.evaluate(a, b, "training")[1],
                         diol.evaluate(c, diol.parse("DIOL-0.1-0"), "training")[1])
        self.assertEqual(diol.evaluate(a, source("BY-NC-SA"), "fusion"),
                         ("data-conflict", ""))
        no_rc = source("BY-SA", "BY-SOW", "BY-TR")
        self.assertEqual(diol.evaluate(a, no_rc, "fusion"),
                         ("direct", source("BY-SA", "BY-SOW", "BY-STR").label()))

    def test_weight_recursion_truth_table(self):
        for mr, orig_o, wm, wo in (
            ("0", "BY-STR-RC", "0", "BY-STR-RC"),
            ("BY-SOW", "BY-TR-RC-NC", "0", "BY-TR-RC-NC"),
            ("BY-RC", "BY-TR", "BY-RC", "BY-TR"),
            ("BY-OW-RC-NC", "BY-RC", "BY-OW-RC-NC", "BY-RC"),
            ("BY-OW", "BY-STR", "0", "0"),
        ):
            original, expected = source(m=mr, o=orig_o), source(m=wm, o=wo)
            p = diol.Profile(original.model, original.output)
            self.assertEqual(p.weights(), diol.Profile(expected.model, expected.output))
            self.assertEqual(p.weights().samples(), p.samples().weights())
            self.assertEqual(p.samples().weights(), p.samples())

    def test_mixed_source_commercial_scope(self):
        a = source(m="BY-RC", o="BY-STR")
        b = source(o="BY-TR-RC-NC")
        x, y = diol.Profile(*a[1:]), diol.Profile(*b[1:])
        expected = source(m="BY-RC", o="BY-STR-RC-NC")
        self.assertEqual(x.weights().join(y.samples()), diol.Profile(*expected[1:]))
        self.assertEqual(x.samples().join(y.samples()), y.samples())
        # M-RC carries O unchanged. Only an explicit O-RC protects commercial use here.
        z = diol.Profile(*source(m="BY-RC", o="BY-STR-RC")[1:])
        self.assertIsNone(z.weights().join(y.samples()))
        self.assertIsNone(z.samples().join(y.samples()))

    def test_training_and_fusion(self):
        a, b, nd = source("BY-SA"), source("BY-NC"), source("BY-ND")
        for x, y, reason in ((a, b, "data-conflict"), (nd, nd, "ND")):
            self.assertEqual(diol.evaluate(x, y, "fusion"), (reason, ""))
            self.assertEqual(diol.evaluate(x, y, "training")[0], "direct")
        self.assertEqual(diol.evaluate(a, b, "distribution"), ("NC", ""))
        self.assertEqual(diol.evaluate(source(), b, "fusion"), ("direct", b.label()))
        for scenario in ("training", "fusion"):
            self.assertEqual(diol.evaluate(nd, diol.parse("DIOL-0.1-NoAI"), scenario),
                             ("NoAI", ""))

    def test_alice_and_bob(self):
        alice, bob = source("BY-NC"), source()
        for data in ("BY-NC", "BY-NC-SA", "BY-NC-ND"):
            restricted = source(data)
            self.assertEqual(diol.evaluate(restricted, bob, "training"), ("direct", "M-0-O-0"))
            self.assertEqual(diol.evaluate(restricted, bob, "distribution"), ("NC", ""))
        self.assertEqual(diol.evaluate(alice, bob, "fusion"), ("direct", alice.label()))
        self.assertEqual(diol.evaluate(source("BY-NC-SA"), bob, "fusion"),
                         ("direct", source("BY-NC-SA").label()))
        self.assertEqual(diol.evaluate(source("BY-NC-ND"), bob, "fusion"), ("ND", ""))
        # Only Bob's separable material remains.
        self.assertEqual(diol.evaluate(bob, diol.parse("DIOL-0.1-0"), "distribution"),
                         ("direct", "keep-originals"))

    def test_sale_keeps_independent_terms(self):
        a = source("BY-SA", "BY-RC", "BY-TR-RC")
        b = source("BY-ND", "BY-NC", "BY-TR-NC")
        self.assertEqual(diol.evaluate(a, b, "training"), ("M+O", ""))
        for other in (b, diol.parse("DIOL-0.1-NoAI"), diol.parse("DIOL-0.1-0")):
            self.assertEqual(diol.evaluate(a, other, "distribution"), ("direct", "keep-originals"))

    def test_nc_follows_samples_not_student_weights(self):
        batch = diol.next_data(diol.BY_OUTPUT["O-BY-STR-RC-NC"])
        self.assertEqual(batch, source("BY-NC", o="BY-STR-RC-NC"))
        self.assertEqual(diol.evaluate(batch, source(), "training"), ("direct", "M-0-O-BY-STR-RC-NC"))
        self.assertEqual(diol.evaluate(batch, source(), "distribution"), ("NC", ""))
        self.assertEqual(diol.evaluate(source(m="BY-NC"), source(), "training"),
                         ("direct", "M-BY-NC-O-0"))


if __name__ == "__main__":
    unittest.main()
