import unittest
from scripts.round2_barrier import conductance, rate, classify, results


class Barrier(unittest.TestCase):
    def test_limits(self):
        self.assertAlmostEqual(rate(),.34722222222222)
        self.assertEqual(conductance(0,.8),1)
        self.assertEqual(conductance(1,.8),0)
        self.assertEqual(conductance(.7,0),1)
        self.assertEqual(classify(.5,1,0),'hold')

    def test_grid_and_breakdown(self):
        data=dict(results())
        self.assertEqual(data['Local shunt bounded'],[3888,0,2997,0,2538,3132])
        for row in data.values():
            self.assertEqual(sum(row),12555)
        g=conductance(.28,.4)
        ref=conductance(.35*.28,.4)
        self.assertLess(g,.6)
        self.assertEqual(classify(g,ref,ref,.74),'hold')
        self.assertEqual(classify(g+.2,ref+.2,ref+.2,.74),'negative')
