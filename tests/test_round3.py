"""Third round. Verify the synthetic arithmetic separately from real-world assumptions."""
import csv
from itertools import product
from pathlib import Path
from fractions import Fraction
from unittest import TestCase

from scripts import round3_gauge as gauge, round3_sparse as sparse, round3_materials as full
from scripts.round3_presence import classify, section
from scripts.round3_alloy import handoff
from scripts.round3_systems import study


class Locator(TestCase):
    def test_bound_and_individual_veto(self):
        for truth,error,bad in product(range(290,301),range(-3,4),range(270,365)):
            good=truth+error
            for pair in ((bad,good),(good,bad)):
                self.assertFalse(any(gauge.checks(*pair)[2:]))

    def test_physical_coupling(self):
        a,b=gauge.loaded(325,295,8)
        self.assertGreater(min(a,b),306)
        self.assertLess(abs(a-b),2)
        for u,v,r in product(range(290,340,5),range(290,340,5),(0,Fraction(1,4),2,8)):
            a,b=gauge.loaded(u,v,r)
            self.assertEqual(a+r*(a-b),u)
            self.assertEqual(b+r*(b-a),v)
            self.assertEqual(min(a,b)-r*abs(a-b),min(u,v))

    def test_study_counts(self):
        rows=gauge.grid()
        self.assertEqual(rows['first path slips'][0],[98,0,98,49,0,0])
        self.assertEqual(rows['common edge error'][0],[98]*6)
        self.assertEqual(rows['clean'][1],[14,14,14,6,24,24])
        counts=list(gauge.coupled_grid())
        self.assertEqual([v for _,v,_ in counts],[[f,0,0] for f in (0,0,3,72,230,248)])
        self.assertEqual(counts[-1][2],[0,700,100])


class Bonds(TestCase):
    def test_layout_and_subsets(self):
        self.assertEqual(list(sparse.old_layout_subsets()),[(1,256,0),(2,1296,0),(3,256,0),(4,1,1)])
        path=Path(__file__).resolve().parents[1]/'07_Experiments_and_Simulations/NX3-layout.csv'
        with path.open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len({r['station'] for r in rows}),16)
        for i in (1,2):
            part=[r for r in rows if int(r['pressing'])==i]
            self.assertEqual([(int(r['x']),int(r['y'])) for r in part],list(sparse.SITES))
            pairs=[(int(r['A']),int(r['B'])) for r in part]
            self.assertEqual(pairs,[sparse.labels(*p,i==2) for p in sparse.SITES])
            self.assertEqual(sorted(pairs),sorted(sparse.PAIRS*2))
        with self.assertRaises(ValueError):
            sparse.contrast(lambda x,y:0,points=sparse.SITES[:-1])

    def test_polynomial_bias(self):
        for d in range(4):
            for i in range(d+1):
                field=lambda x,y:x**i*y**(d-i)
                for flip in (False,True):
                    self.assertEqual(sparse.contrast(field,-6,flip),-6)
                    self.assertEqual(full.contrast(sparse.GRID,field,-6,flip),-6)
        quartic=lambda x,y:Fraction(x**3*y,8)
        self.assertEqual(sparse.contrast(quartic),6)
        self.assertEqual(sparse.contrast(quartic,reverse=True),-6)
        self.assertEqual(full.contrast(sparse.GRID,quartic),0)
        self.assertEqual(full.contrast(sparse.GRID,lambda x,y:0,ceiling=96),-4)


class OtherLeads(TestCase):
    def test_coupon_presence(self):
        empty,step=section(0),section()
        missing=lambda j:empty if 11<=j<21 else step
        self.assertEqual(classify(empty,missing,step,range(0,100,25)),'shape')
        self.assertEqual(classify(empty,missing,step,range(100)),'review')
        self.assertEqual(classify(empty,lambda j:empty,step,range(100)),'review')

    def test_rack_handoff(self):
        self.assertEqual(handoff(15,True,True,False,False,False),'captured')
        self.assertEqual(handoff(16,True,True,False,False,False),'hold')
        self.assertEqual(handoff(16,True,True,False,True,False),'unsafe release')
        self.assertEqual(handoff(0,True,True,False,False,True),'wrong input retained')

    def test_replay_bias(self):
        rows=study(.01)
        self.assertEqual(len(rows),80)
        self.assertEqual(sum(r[3]>r[4] for r in rows),6)
        self.assertEqual(sum(r[3]<r[4] for r in rows),1)
        self.assertEqual([sum(r[j] for r in rows) for j in (3,4)],[1851,1848])
