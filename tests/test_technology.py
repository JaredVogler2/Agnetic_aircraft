import unittest
from random import Random
from scripts.round2_technology import LOADS, invert, observe, ports


class TestTechnology(unittest.TestCase):
    def test_exact_recovery_and_hidden_drift(self):
        for _, z, k2 in ports(.2, .5, .1, -.01):
            for drift in (0, .04):
                estimate, residual = invert([k2/(z+drift+l) for l in LOADS])
                self.assertAlmostEqual(estimate, z+drift)
                self.assertLess(residual, 1e-12)

    def test_asymmetry_and_common_blindness(self):
        for r in (.10, .50):
            contrast, _ = observe(ports(r, r, .2, .03), Random(3), 0)
            self.assertGreater(abs(contrast[0]), 0)
            self.assertAlmostEqual(contrast[3], 0)
            self.assertAlmostEqual(contrast[4], 0)

    def test_interchanging_axes(self):
        a, _ = observe(ports(.1, .5), Random(3), 0)
        b, _ = observe(ports(.5, .1), Random(3), 0)
        for u, v in zip(a, b):
            self.assertAlmostEqual(u, -v)
