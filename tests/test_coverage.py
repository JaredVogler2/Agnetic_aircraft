from itertools import product
from pathlib import Path
import json,unittest
from scripts.round2_coverage import check,bounds


class Coverage(unittest.TestCase):
    def setUp(self):
        self.case=json.loads((Path(__file__).resolve().parents[1]/'data/coverage.json').read_text())
        self.a,self.b,self.c=self.case['pieces']

    def test_shared_vs_independent(self):
        self.assertEqual(check(self.case),[dict(requirement='B-1',reason='splice at risk',
            pair=['D-1','D-2'],range=[2,6],minimum=3)])
        self.b['start'][1]={'left':1}
        self.assertEqual(check(self.case),[])
        self.b['start'][1]={'left':-1}
        self.assertEqual(check(self.case)[0]['range'],[2,6])

    def test_duplicates_and_side(self):
        self.c['layer']='tape'
        self.assertIn('missing layer',[r['reason'] for r in check(self.case)])
        self.c['side']='lower'
        self.assertIn('unmatched instruction',[r['reason'] for r in check(self.case)])

    def test_contradiction_and_gap(self):
        self.a['end']=[42,{}]
        self.assertEqual(check(self.case)[0]['span'],[42,48])
        self.b['mapped']=False
        self.assertEqual(check(self.case)[0]['reason'],'unverified datum or mapping')
        self.b['order']=1
        self.assertEqual(check(self.case)[0]['reason'],'ambiguous instruction order')

    def test_single_physical_application(self):
        self.a['end']=[100,{}]
        self.case['pieces'].remove(self.b)
        self.assertEqual(check(self.case),[])
        self.a['end']=[100,{'offset':1}]
        self.assertEqual(check(self.case)[0]['reason'],'end at risk')

    def test_play_and_reindexing(self):
        left=[520,{'shared':10,'left':6}]
        self.assertEqual(bounds(left,[480,{'shared':10,'right':6}]),(28,52))
        self.assertEqual(bounds(left,[480,{'new_seating':10,'right':6}]),(8,72))

    def test_invalid_input(self):
        self.a['mapped']='false'
        self.assertEqual(check(self.case)[0]['reason'],'unverified datum or mapping')
        for invalid in (True,0.9,float('nan'),float('inf'),None):
            self.a['end'][1]['left']=invalid
            with self.assertRaises(ValueError):
                check(self.case)

    def test_exact_box(self):
        for a,b,c,d in product(range(-2,3),repeat=4):
            A=[52,{'x':a,'y':b}]
            B=[48,{'x':c,'y':d}]
            corners=[(52+a*i+b*j)-(48+c*i+d*j) for i,j in product((-1,1),repeat=2)]
            self.assertEqual(bounds(A,B),(min(corners),max(corners)))
