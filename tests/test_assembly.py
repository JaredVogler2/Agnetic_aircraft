"""Checks for A2-0003 equilibrium, observability and published synthetic output."""
import unittest

from scripts import round2_assembly as model


class AssemblyStudy(unittest.TestCase):
    def test_static_and_linear_checks(self):
        model.checks()

    def test_rigid_offset_is_hidden_by_differencing(self):
        sample = ((50, 50, 50), (2, 2, 2), 1, (1, 1, 1))
        shifted = ((50, 54, 50), *sample[1:])
        noise = [[0]*3]*4
        for pattern in model.METHODS.values():
            a = model.protocol(sample, pattern, noise)
            b = model.protocol(shifted, pattern, noise)
            for left, right in zip(a, b):
                self.assertEqual(right[1]-left[1], 4)
            self.assertEqual(a[2][1]-a[3][1], b[2][1]-b[3][1])

    def test_linear_reconstruction_breaks_at_first_contact(self):
        sample = ((10, 3.5, 10), (1, 1, 1), 0.01, (1, 1, 1))

        def difference(direction):
            a, b = model.protocol(sample, direction, [[0]*3]*4)[2:]
            return model.dot(model.Q, a) - model.dot(model.Q, b)
        self.assertGreater(abs(difference(model.Q) - difference(model.U)
                               + 3*difference(model.E)), 0.1)

    def test_published_counts(self):
        weights = {name: model.fit(mode) for name, mode in model.METHODS.items()}
        for shifted, bias, counts in [(False, 0, (169, 129, 121)),
                                      (True, 0, (733, 630, 635)),
                                      (False, 4, (311, 242, 256))]:
            errors = model.errors(weights, shifted, bias)
            self.assertEqual(tuple(model.statistics(v)[2] for v in errors.values()), counts)
