"""Synthetic regression tests. Run with python -m unittest discover -s tests -v."""
import json
import math
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/model-verification"
sys.path.insert(0, str(PLUGIN / "skills/model-verification/scripts"))
from verification import compare, paired_mean, paired_jackknife


class NumericTests(unittest.TestCase):
    def test_trace(self):
        x = 8
        trace = []
        for _ in range(2):
            x = (x + 2) / 2
            trace.append(x)
        result = compare([6., 5.], trace)
        self.assertEqual(result["first_index"], [0])
        self.assertEqual(result["n_failed"], 2)
        self.assertEqual(result["max_abs_error"], 1.5)
        self.assertEqual(compare([6., 5.], [8/2 + 2, 6/2 + 2])["status"], "PASS")

    def test_shape(self):
        self.assertEqual(compare([[1, 2]], [1, 2])["reason"], "shape")

    def test_nonfinite(self):
        self.assertEqual(compare([2, np.nan], [2, np.nan])["reason"], "nonfinite")
        self.assertEqual(compare([np.inf], [3.])["status"], "FAIL")

    def test_exact_integers(self):
        self.assertEqual(compare(np.array([0], dtype="uint64"),
                                 np.array([2**64-1], dtype="uint64"))["max_abs_error"], 2**64-1)
        with self.assertRaises(ValueError):
            compare([1], [2], atol=1)

    def test_tolerances(self):
        self.assertEqual(compare(0.0, 1e-14, atol=1e-13)["status"], "PASS")
        self.assertEqual(compare(0.0, 1e-8, atol=1e-13)["status"], "FAIL")
        self.assertEqual(compare(10., 11., rtol=.095)["status"], "FAIL")
        with self.assertRaises(ValueError):
            compare([1.], [1.], rtol=-1)

    def test_empty(self):
        with self.assertRaises(ValueError):
            compare([], [])


class PairTests(unittest.TestCase):
    a = {"a": 3., "b": 5., "c": 2., "d": 10.}
    b = {"d": 10., "b": 10., "a": 4., "c": 4.}

    def test_id_alignment(self):
        ans = paired_mean(self.a, self.b)
        self.assertEqual(ans["n"], 4)
        self.assertAlmostEqual(ans["delta"], 2.)
        self.assertAlmostEqual(ans["mcse"], math.sqrt(14/12))

    def test_signal_direction(self):
        self.assertAlmostEqual(paired_mean(self.b, self.a)["delta"], -2.)

    def test_bad_pairs(self):
        with self.assertRaises(ValueError):
            paired_mean(self.a, {"a": 3, "b": 5, "c": 2, "e": 10})
        with self.assertRaises(ValueError):
            paired_mean(self.a, {**self.b, "a": np.nan})
        with self.assertRaises(ValueError):
            paired_mean({1: 2}, {1: 3})

    def test_jackknife_mean(self):
        ans = paired_jackknife(self.a, self.b, np.mean)
        self.assertAlmostEqual(ans["mcse"], math.sqrt(14/12))

    def test_nonlinear_same_pair_deleted(self):
        a = {"a": [1., 2.], "b": [3., 4.], "c": [5., 6.]}
        b = {"c": [5., 6.], "b": [1., 2.], "a": [1., 2.]}
        ans = paired_jackknife(a, b, lambda x: x.var(axis=0).mean())
        # Full paired difference: 32/9 minus 8/3. Leave-one-pair differences: 3, 0, -1.
        self.assertAlmostEqual(ans["delta"], 8/9)
        self.assertAlmostEqual(ans["mcse"], math.sqrt(52/9))

    def test_statistic_must_be_finite_scalar(self):
        with self.assertRaises(ValueError):
            paired_jackknife(self.a, self.b, lambda x: x)


class ReleaseTests(unittest.TestCase):
    def test_manifest(self):
        p = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(p["name"], "model-verification")
        for key in ["composerIcon", "logo"]:
            self.assertTrue((PLUGIN / p["interface"][key]).is_file())
        self.assertTrue((PLUGIN / p["skills"] / p["name"] / "SKILL.md").is_file())

    def test_allowlist(self):
        sys.path.insert(0, str(ROOT))
        from build import FILES
        for item in FILES:
            self.assertTrue((PLUGIN / item).is_file())


if __name__ == "__main__":
    unittest.main()
