import math
import unittest

from scripts import round2_sealants as model


class SealantOpticsTests(unittest.TestCase):
    def test_geometry(self):
        self.assertEqual(model.lengths(4.0), (0.0, 6.0))
        for offset in (2.9, 5.0):
            with self.assertRaises(ValueError):
                model.lengths(offset)

    def test_identifiability(self):
        for a, b in ((0.3, 0.2), (0.0, 0.3), (0.5, 0.0)):
            readings = [math.exp(-model.optical_depth(x, a, b))
                        for x in (model.NEAR, model.FAR)]
            i, o = model.invert(*readings)
            self.assertAlmostEqual(i, a)
            self.assertAlmostEqual(o, b)
        for readings in ((0, 1), (1, 0.5), (1.01, 1)):
            with self.assertRaises(ValueError):
                model.invert(*readings)

    def test_failures(self):
        cases = list(model.experiment())
        self.assertEqual(len(cases), 9)
        self.assertTrue(any(c["one_chord"] < c["radial"] - 1e-8 for c in cases))
        for c in cases:
            self.assertAlmostEqual(c["two_chords"], c["radial"])
            self.assertAlmostEqual(c["hidden"], 0.5)
            self.assertLess(c["bypass"], c["radial"])
            self.assertLess(c["opposed"], c["one_way"])
            self.assertLess(c["radial"], c["opposed"])
