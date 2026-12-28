import unittest
from scripts.round2_memory import observe,lower,run


class Paired(unittest.TestCase):
    def test_bound_vs_reachable_pairs(self):
        for reach in range(11):
            for change in range(25):
                for play in (0,3,6):
                    observed=min(40+x-y-2*play
                                 for x in range(-reach,reach+1)
                                 for y in range(-reach,reach+1) if abs(x-y)<=change)
                    self.assertEqual(observed,lower(40,play,reach,change))

    def test_stale_pair_and_witnesses(self):
        a,b,c=('left',510,True),('release',None,True),('right',470,True)
        for row in ([],[a],[c],[a,c],[a,b,b,c],[a,b,c,a],[a,b,('right',470,False)]):
            self.assertIsNone(observe(row))
        self.assertEqual(observe([a,b,c,('left',530,True),b,('right',490,True)]),40)
        self.assertEqual(observe([a,b,c,a,b,('right',490,True)]),20)

    def test_counts(self):
        data=run()
        self.assertEqual(data['runs'],1875)
        self.assertEqual(data['paired errors vs observed'],0)
        self.assertGreater(data['unseen shortfall if full reset allowed'],0)

class Trial(unittest.TestCase):
    def test_worksheet_and_counterexample(self):
        from scripts.round2_trial import cases,retention,METHODS
        from collections import Counter
        rows=list(cases())
        self.assertEqual(len({k[0] for k,_ in rows}),420)
        self.assertEqual(Counter(k[1] for k,_ in rows),{m:140 for m in METHODS})
        self.assertEqual(sum(s[-1]=='none' for _,s in rows),360)
        self.assertEqual([r[2:] for r in retention()],[(False,False,False),(True,False,False),
                                                       (True,True,False),(True,True,True)])

    def test_single_marker_and_trip(self):
        from itertools import product
        for l1,l2,r1,r2 in product(range(-3,4),repeat=4):
            left=min(520+l1,520+l2)
            right=(480+r1,480+r2)
            self.assertEqual(all(x<=left-40 for x in right),left-max(right)>=40)
