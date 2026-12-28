import unittest
from math import sqrt
from scripts.round2_foot import residuals
from scripts.round2_span import geometry,outputs
from scripts.round2_ladder import read
from scripts.round2_transfer import compare


class Sector(unittest.TestCase):
    def test_cubic_rejection_and_alias(self):
        self.assertEqual(residuals([i**3 for i in range(-2,3)])[0],0)
        for r in (1.25,sqrt(2),2,2.5):
            e,w=outputs([3+2*x-5*x*x for x in (-r,-1,0,1,r)],r)
            self.assertAlmostEqual(e,0)
            self.assertAlmostEqual(w,0)
        for mask,signal in [([0,0,30,0,0],30),([0,30,30,30,0],-30),([0,15,30,15,0],0)]:
            e,w=outputs(mask,sqrt(2))
            self.assertAlmostEqual(e,signal)
            self.assertEqual(w,0)
        e,w=outputs([0,30,30,0,0],sqrt(2))
        self.assertAlmostEqual(e,0)
        self.assertNotEqual(w,0)

    def test_indistinguishable_clean_and_dirty_surfaces(self):
        r=sqrt(2)
        x=(-r,-1,0,1,r)
        dirty=[u**3/2 + (u in (0,1)) for u in x]
        clean=[1+u-u*u/2 for u in x]
        for a,b in zip(dirty,clean):
            self.assertAlmostEqual(a,b)
        for signal in outputs(dirty,r):
            self.assertAlmostEqual(signal,0)

    def test_ratio_and_ladder(self):
        self.assertGreater(geometry(sqrt(2))[2],geometry(2)[2])
        s=sqrt(2)
        self.assertAlmostEqual(max(read([4*x*x for x in [0,-1,1,-s,s,-2,2]],4)[1:]),0)
        self.assertAlmostEqual(max(read([50]*7,0)),0)

    def test_transfer_counts(self):
        _,data=compare()
        self.assertEqual(data['step'][3],2765)
        self.assertEqual(data['step'][6],3129)
        self.assertEqual(data['round'][6],1617)
        self.assertEqual(data['clean*'][6],160)
