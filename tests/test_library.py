import json, re, unittest,sys
from pathlib import Path
from xml.etree import ElementTree
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import models
db=json.loads((ROOT/'data/graph.json').read_text())

class TestLibrary(unittest.TestCase):
    def test_edges(self):
        seen=set()
        todo=['BRF-0787']
        while todo:
            k=todo.pop()
            if k in seen:continue
            seen.add(k)
            links=db[k]['links']
            self.assertEqual(len(links),len(set(links)),k)
            for y in links:
                self.assertIn(k,db[y]['links'])
                todo.append(y)
        self.assertEqual(set(db),seen)
    def test_coverage(self):
        titles=set()
        for k,x in db.items():
            self.assertEqual(k,x['id'])
            if k.startswith('INV-'):
                self.assertNotIn(x['title'].casefold(),titles)
                titles.add(x['title'].casefold())
                self.assertTrue({'PRB','SCI','RTE'}<={i[:3] for i in x['links']})
                self.assertEqual(x['score'],sum(i*w for i,w in zip(x['ratings'],[5,4,3,3,2,1,1,1],strict=True)))
            if k.startswith('CMP-'):
                self.assertGreaterEqual(sum(i.startswith('PAT-') for i in x['links']),3)
        self.assertGreaterEqual(len(titles),100)
        self.assertGreaterEqual(sum(k.startswith('DEV-') for k in db),25)
        self.assertGreaterEqual(sum(k.startswith('CMP-') for k in db),10)
    def test_claims(self):
        for no,x in json.loads((ROOT/'data/patents.json').read_text()).items():
            n=x.get('number',1)
            self.assertTrue(x['claim'].startswith(str(n)+'. '),no)
            self.assertIn('Claim '+str(n)+'\n'+x['claim'],db['PAT-US'+no]['body'])
    def test_models(self):
        self.assertEqual([sum(r['unsafe'] and not r[k] for r in models.gap()) for k in ['loop','dual']],[6,4])
        self.assertEqual([sum(r['unsafe'] and not r[k] for r in models.ledger()) for k in ['timer','logged','guard']],[0,16,6])
    def test_exports(self):
        data=(ROOT/'dashboard/data.js').read_text()
        self.assertEqual(json.JSONDecoder().raw_decode(data[len('const db='):])[0],db)
        index=(ROOT/'MASTER_INDEX.md').read_text()
        for k in db:self.assertIn('index.html#'+k+')',index)
        for p in ROOT.glob('08*/*.svg'):ElementTree.parse(p)
    def test_links(self):
        for p in ROOT.rglob('*.md'):
            for href in re.findall(r'\]\(([^)]+)\)',p.read_text()):
                if href.startswith(('https://','http://','#')):continue
                target,_,anchor=href.partition('#')
                self.assertTrue((p.parent/target).exists(),(p,href))
                if target.endswith('index.html') and anchor:self.assertIn(anchor,db)

class SecondRound(unittest.TestCase):
    def test_frozen_decisions(self):
        for k in ('INV-0021','REV-ASM','REV-TEC'):
            self.assertEqual(db[k]['status'],'Superseded')
            self.assertEqual(db[db[k]['update']]['status'],'Rejected')
        self.assertEqual(db['QUE-0006']['status'],'Dormant')
        self.assertIn('LAB-M4',db['QUE-M4']['links'])

    def test_studies(self):
        self.check_reports('round2','LAB-')
        self.check_reports('round3','R3-')

    def check_reports(self,edition,prefix):
        base=ROOT/'06_Technical_Development'/edition
        reports={x['source']:x for x in db.values() if x['id'].startswith(prefix)}
        self.assertEqual(set(reports),{p.name for p in base.glob('*.md')})
        for file,study in reports.items():
            self.assertEqual((base/file).read_text(),study['body'])
            for link in study['local'].values():
                if link.startswith('#'):
                    self.assertIn(link[1:],db)
            for url in re.findall(r'\]\((https://[^)]+)\)',study['body']):
                self.assertTrue(any(db[i].get('url')==url for i in study['links']),url)
