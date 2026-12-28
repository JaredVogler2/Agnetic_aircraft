"""Compile append-only source tables into a local research library."""
from pathlib import Path
from collections import defaultdict
import json, re, itertools
from models import report
from campaign import compile_round

ROOT=Path(__file__).resolve().parents[1]
def write(path,s):
    (ROOT/path).write_text(s.rstrip()+'\n',encoding='utf8')
def rows(name):
    return [s.split('|') for s in (ROOT/f'data/{name}.psv').read_text().splitlines()]
def ident(k,n): return f'{k}-{n:04}'
def folder(n): return next(ROOT.glob(f'{n:02}_*')).name
def doc(n,s):write(folder(n)+'/README.md',s)
records={}
def add(id,title,body,links=(),status='Proposed',**kw):
    if id in records or not title or not body:raise ValueError(id)
    records[id]=dict(id=id,title=title,body=body,links=list(dict.fromkeys(links)),status=status,**kw)
def link(id):return f'[{id}](../dashboard/index.html#{id})'
def table(id):
    x=records[id]
    return f"## {id} · {x['title']}\n\n{x['status']}\n\n{x['body']}\n\n"+' · '.join(map(link,x['links']))+'\n\n'

port=rows('portfolio')
eng=rows('engineering')
art=rows('art')
scores=rows('scores')
assert len(port)==len(eng)==len(scores)
sources=defaultdict(list)
for i,(year,name,url,finding,targets) in enumerate(rows('sources'),1):
    id=ident('SRC',i)
    add(id,name,f'{year} · {finding}\n\n{url}',status='Investigating',year=int(year),url=url)
    for target in targets.split(): sources[int(target)].append(id)
patents=json.loads((ROOT/'data/patents.json').read_text())
for no,p in patents.items():
    id='PAT-US'+no
    relation=['PAT-US'+p['cited']] if p['cited'] in patents else []
    add(id,p['title'],f"""{p['owner']} · {p['date']} · {'Application' if len(no)==11 else 'Grant'} · status unchecked
US counterpart {p['related'] or 'unverified'} · citation lead {p['cited'] or 'unverified'}

Claim {p.get('number',1)}
{p['claim']}

Figure text
{p['figure'] or 'No caption extracted'}

{p['url']}""",relation,'Investigating',url=p['url'])
criteria=['Patent potential','Operational value','Feasibility','Boeing fit','Defensibility','Test ease','Scale','Licensing']
rubric=[
['No differentiated claim established','Narrow arrangement with strong combination risk','Specific coupled features warrant search'],
['Unclear payoff','One local task targeted','Potential rework or delay avoided, incidence unknown'],
['Research dependency','Unresolved material or integration barrier','Plausible custom rig','Standard bench components'],
['Remote analogy','Indirect fit','Relevant supporting process','Direct assembly or service task','Closeout or structural assembly priority'],
['Easy substitution','Several bypasses','Calibration or fixture know-how may matter'],
['Major materials program','Special instrumentation','Custom fixture','Accessible bench comparison','Simple consumable trial'],
['Single setup','Geometry specific','Adapters required','Reusable across programs'],
['Captive process','Niche supplier','Adjacent industrial use','Broad tooling market']]
weights=[5,4,3,3,2,1,1,1]
tags=['thermal reference','motion reference','flow reference','flow debris','flow moisture','motion reference','flow reference','motion surface','motion reference','surface debris','time reference','time identity','identity reference','surface reference','moisture time','thermal reference','surface time','thermal time','motion surface','time identity','surface pressure','motion reference','time identity','motion pressure','surface motion']
models=report()
doc(7,models+'\n\n## Round three\n\n[Eight-site layout sheet](NX3-layout.csv) · [Design notes](../06_Technical_Development/round3/sparse.md) · [Gauge comparison](../06_Technical_Development/round3/opposed.md) · [All new models](../00_Executive_Summary/round3.md)')
for j in [1,6,11]:
    section=models.split('## '+ident('SIM',j))[1].split('##')[0]
    add(ident('SIM',j),port[j-1][0]+' • stress test','Synthetic only. '+section,[ident('INV',4*j-3),ident('EXP',j)],'Investigating')
for j,(p,e,score) in enumerate(zip(port,eng,scores),1):
    problem,cause,field,science,*concepts=p
    baseline,limit,model,build,test,risk,bypass,market,cost=e
    assert len(concepts)==4 and len(score[0].split())==4
    pr,sc,ex,lead,dev,rt,hy,fail,opp,que=[ident(k,j) for k in ['PRB','SCI','EXP','INV','DEV','RTE','HYP','FML','OPP','QUE']]
    lead=ident('INV',4*j-3)
    ids=[ident('INV',4*j-3+a) for a in range(4)]
    patents_here=[]
    search='No focused prior-art query yet. Search next for '+problem
    assessment='Unscreened transfer hypothesis. No program incidence established.'
    if j<=len(art):
        nos,a,b,c,*rest=art[j-1]
        r1,r2,r3,assessment,terms=rest
        patents_here=['PAT-US'+v for v in nos.split()]
        search='Justia title and claim screen • '+terms+' (term cluster). See collection log for limits.'
        chart='\n\n'.join(f'{x} · claim 1 • {t}' for x,t in zip(patents_here,[r1,r2,r3]))
        if j<=10:
            ca,cb,cc,attack,next_terms=rows('challenges')[j-1]
            chart+=f'\n\nA • {ca}.\n\nB • {cb}.\n\nC • {cc}.\n\nAdverse case • {attack}.\n\nSearch next • {next_terms}.'
        draft=f'Working claim 1. A test apparatus comprising {a}, coupled to {b}.\n\nClaim 2. The apparatus of claim 1 wherein {c}.'
        add(ident('CMP',j),concepts[0].split(':')[0]+' • feature comparison',f'A • {a}\nB • {b}\nC • {c}\n\n{chart}\n\nCombination challenge • {assessment}\n\n{draft}\n\nOther linked documents are context or citation leads. No finding of novelty.',[lead,rt,*patents_here],'Awaiting Evidence')
    evidence=sources[j]+patents_here
    support=', '.join(evidence) or 'Analogical reasoning only. No external source verified.'
    add(pr,problem,f'{cause}.\n\nComparator • {baseline}. {limit}.\n\nEvidence scope • {support}',[rt,sc,*ids,*evidence],'Investigating',program=j in [1,4,5,6,7,9,11,23])
    add(sc,science,field+' transfer hypothesis. '+model,[pr,rt,*sources[j]],'Investigating',tags=tags[j-1].split())
    name,idea=concepts[0].split(': ',1)
    status='Awaiting Experimentation' if j<=10 else 'Awaiting Evidence'
    hypothesis=f'{idea}. Expected to improve on {baseline.lower()} only if the comparison below survives.'
    add(hy,name+' • hypothesis',hypothesis+'\n\n'+test,[lead,sc,ex],status)
    add(fail,problem+' • failure mode',risk,[dev,lead,ex],status)
    add(ex,name+' • falsification',test+'.\n\nPilot only. Use independent ground truth, randomize order and report misses, false alarms, damage and time. No physical observations.',[lead,rt,dev],status)
    add(opp,market.title(),f'Explore {bypass.lower()} as a competing implementation for {market}. Compare cost and robustness to {baseline.lower()}.',[lead,rt], 'Queued')
    add(dev,name+' • technical review',f"""Comparator • {baseline}. {limit}.

Mechanism • {idea}.

Model • {model}.

Build and scale • {build}.

Failure • {risk}.

Test • {test}.

Alternative • {bypass}. Adjacent market • {market}.

Planning assumption • USD {cost}k for an exploratory study, sensitivity 0.5–2×. No quote. At USD 100 net benefit per successful use, {int(cost)*10} uses to recover nominal study cost before qualification. No savings forecast.

Off-aircraft only. Control tool accountability, material compatibility and calibration. Require independent engineering, process and certification review before any production credit.""",[lead,sc,ex,fail,opp,*evidence],status,cost=int(cost))
    add(rt,problem+' • '+field,f"""2026-12-28 · Objective • reduce {problem.lower()}.

Cause • {cause}. Hypothesis • {hypothesis}

Principle • {science}. {model}.

Method • comparator analysis and dimensional screen. {search}

Evidence • {support}

Finding • {assessment}

Countercase • {limit}. {risk}.

Alternatives • """+', '.join(t.split(':')[0] for t in concepts[1:])+f""". Also consider {bypass.lower()}.

Decision • retain for falsification only. Unknown incidence and relative performance. Reopen development on evidence of a repeatable advantage over {baseline.lower()}.

Next • {test}.""",[pr,hy,sc,ex,dev,*ids,*evidence],status)
    for k,(id,t,code) in enumerate(zip(ids,concepts,score[0].split())):
        title,mechanism=t.split(': ',1)
        nums=list(map(int,code))
        assert len(nums)==8 and min(nums)>0
        total=sum(a*b for a,b in zip(nums,weights))
        why='\n'.join(f'{key} {v}/5 • {scale[v-1]}' for key,v,scale in zip(criteria,nums,rubric))
        gate=assessment if not k else 'Alternative only. No individual claim search. Compare against '+baseline.lower()+' and reject if it cannot address '+cause.lower()+'.'
        add(id,title,f'{mechanism}.\n\nProblem • {problem}. {cause}.\n\n{gate}\n\nWeighted screen {total}/100 · low confidence. Engineering judgments from mechanism and linked problem, no financial or legal validation.\n\n{why}',[pr,rt,sc,*([dev,ex,hy,fail,opp,*evidence] if not k else [lead])],status if not k else 'Proposed',score=total,ratings=nums,group=j,primary=k==0,program=records[pr]['program'],tags=tags[j-1].split())
    action=test if j<=10 else 'First verify incidence and baseline for '+problem.lower()+'. Then '+test
    if j==11:action='Look for contemporary public removal dispositions and independent exposure counts before hardware. Compare timer benchmark in SIM-0011.'
    add(que,name+' • next decision',action,[lead,ex,rt],'Queued',priority=records[lead]['score']+100/int(cost)+(8 if j in [6,11] else 0))
for row in rows('review'):
    j=int(row[0])
    roles=['Examiner','Competitor','Chief engineer','Mechanic','Materials','Certification','Finance','Design around','Revision and second decision']
    add(ident('REV',j),port[j-1][0]+' • red team','\n\n'.join(a+' • '+b for a,b in zip(roles,row[1:],strict=True)),[ident('INV',4*j-3),ident('CMP',j)],'Awaiting Evidence')
for i,(j,title,why) in enumerate([(6,'Single loop clearance','Reversible closure is invisible to hysteresis. SIM-0006. Reopen only with an independent geometry reference.'),(11,'Ledger replacing timer','Hidden loads and weak cells escape. SIM-0011. Revisit if independent measurements bound both.'),(1,'Tack-free release','Surface tack does not establish core conversion or durable adhesion. Require sections and aging.'),(7,'Two jet taper monopoly','US10775162 claim 1 already teaches spaced outlets. Search switching rather than layout.'),(4,'Static vacuum proof','Deadheading can maintain suction with no chip transport. Require mass balance.')],1):
    add(ident('REJ',i),title,why,[ident('INV',4*j-3)],'Rejected')
for line in (ROOT/folder(15)/'README.md').read_text().splitlines():
    if line.startswith('- DEC-'):
        add(line[2:10],'Research decision '+line[6:10],line[13:],[ident('PRB',11) if line[2:10] in ('DEC-0003','DEC-0005') else 'BRF-0787'],'Investigating')
add('BRF-0787','787 Dreamliner • program assessment',(ROOT/folder(0)/'787.md').read_text(),[ident('PRB',i) for i in [1,4,5,6,7,9,11,23]],'Investigating')
for n,file,j in [('ASM','assembly',6),('SEA','sealant',1),('TEC','technology',25)]:
    path=ROOT/folder(6)/(file+'-review.md')
    refs=['PAT-US'+v for v in re.findall(r'patents.justia.com/patent/(\d+)',path.read_text())]
    refs+=[i for i in re.findall(r'\b[A-Z]{3}-[0-9]{4}\b',path.read_text()) if i in records]
    refs+=[i for i,v in records.items() if i.startswith('SRC-') and v['url'] in path.read_text()]
    add('REV-'+n,path.read_text().splitlines()[0].strip('# '),path.read_text(),['BRF-0787',ident('PRB',j),*refs],'Investigating')
records['DEV-0008']['links'].append('PAT-US12836241')
records['REV-ASM']['links'].append('SRC-0023')
compile_round(ROOT,rows("round2"),rows("round3"),records,add)
def group(prefix):return [x for x in records.values() if x['id'].startswith(prefix+'-')]
leads=[x for x in group('INV') if x['primary']]
for tag in sorted({t for x in leads for t in x["tags"]}):
    add("TAG-"+tag.upper(),tag.capitalize()+" • shared variable","Mechanism search facet. Similar variables can have different units, calibration and failure modes.",[ident("SCI",x["group"]) for x in leads if tag in x["tags"]],"Investigating")
pairs=[]
for a,b in itertools.combinations(leads,2):
    common=set(a['tags'])&set(b['tags'])
    if common and len(common)==1:
        pairs.append((a['score']+b['score'],a['id'],b['id'],next(iter(common))))
for _,a,b,tag in sorted(pairs,reverse=True)[:15]:
    add('X-'+a[4:]+'-'+b[4:],records[a]['title']+' × '+records[b]['title'],f'Candidate transfer via {tag}. Compare the two linked failure controls under one seeded disturbance. Reject transfer if the observable has different units or timing without calibration. Algorithmic suggestion only.',[a,b],'Queued')
for k,x in records.items():
    for y in x['links']:
        if y==k or y not in records: raise ValueError((k,y))
        if k not in records[y]['links']:records[y]['links'].append(k)
for prefix,num in [('PRB',1),('RTE',2),('SCI',3),('INV',4),('PAT',5),('DEV',6),('CMP',10),('REJ',12),('OPP',13),('X',14),('QUE',16),('SRC',18)]:
    items=group(prefix)
    if prefix=='QUE':items.sort(key=lambda x:-x['priority'])
    if prefix=="DEV":items+=group("FML")
    if prefix=="SRC":items+=group("CIT")
    if prefix=='RTE':items+=group('HYP')
    content='# '+folder(num)[3:].replace('_',' ')+'\n\n'+''.join(table(x['id']) for x in items)
    write(folder(num)+'/index.md',content)
write(folder(7)+'/protocols.md','# Experiment register\n\n'+''.join(table(x['id']) for x in group('EXP')))
doc(11,'# Disclosure gate\n\nReview the [latest engineering and prior-art decisions](../00_Executive_Summary/round3.md) first.\n\nNo filing packages endorsed. Each candidate still lacks controlled performance, an adequate independent claim search across jurisdictions and documented human inventive contribution. Public disclosure may foreclose rights. The following are challenges to draft concepts.\n\n'+''.join(table(x['id']) for x in group('REV') if x['id'][-1].isdigit()))
rankers={'Weighted screen':weights,'Patent potential':[1,0,0,0,0,0,0,0],'Economic exposure':[0,1,0,0,0,0,0,0],'Speed':[0,0,2,0,0,1,0,0],'Low cost proxy':[0,0,0,0,0,1,0,0],'Transformation proxy':[0,1,-2,1,0,0,1,0],'Scientific originality proxy':[1,0,-2,0,0,0,0,0],'Portfolio':[1,0,0,0,1,0,1,0],'Independent inventor':[1,0,0,0,0,2,0,1],'Physical prototype':[0,0,2,0,1,2,0,0],'Research value':[1,1,-1,1,0,0,0,0]}
rankings={}
for name,w in rankers.items():
    def key(x):return (sum(a*b for a,b in zip(x['ratings'],w)),x['score'])
    rankings[name]=[x['id'] for x in sorted(group('INV'),key=key,reverse=True)]
write('MASTER_INDEX.md','# Research catalog\n\n[Dashboard](dashboard/index.html) · [787 focus](00_Executive_Summary/787.md) · [Rankings](09_Financial_Analysis/README.md)\n\n'+'\n'.join(f"- [{k}](dashboard/index.html#{k}) {x['title']}" for k,x in sorted(records.items())))
doc(9,'# Scenario economics and independent screens\n\n[Third-round investment screen](../00_Executive_Summary/round3.md) · [Gauge ownership review](../06_Technical_Development/round3/patentability.md)\n\nRead the [787 handoff cost comparison](../06_Technical_Development/round2/business.md) before considering tooling.\n\nNo observed savings. Net annual USD = uses × (hours avoided × loaded hourly rate − consumables − expected rework cost per use) − fixed support. Recover study cost only if net positive. At 1000 uses, 0.5 h, $80/h, $15 variable and $10k support, net is $15k. Halving time saved produces a $5k annual loss. Add qualification and deployment separately. Do not add labor and delay without demonstrating independence. Study envelopes are assumptions for bench planning.\n\nScores use '+', '.join(criteria)+' in order. Weights 25/20/15/15/10/5/5/5 percent. Levels and rationale are shown per invention. Scores are conservative ordinal triage only. Low feasibility in exploration lists signals research distance, not evidence of novelty. Ties use weighted screen then ID.\n\n'+'\n\n'.join('## '+n+'\n\nCoefficients '+str(rankers[n])+'\n\n'+' · '.join(map(link,ids)) for n,ids in rankings.items()))
for j,labels in enumerate(rows("drawings"),1): records[ident("INV",4*j-3)]["diagram"]=labels
write('data/graph.json',json.dumps(records,indent=2,ensure_ascii=False))
write('dashboard/data.js','const db='+json.dumps(records,ensure_ascii=False)+', rankings='+json.dumps(rankings)+';')
print(len(records),'nodes',sum(len(x['links']) for x in records.values())//2,'edges',len(group('PAT')),'patent documents')
from html import escape
for j,labels in enumerate(rows('drawings'),1):
    cells=[(10,85),(195,15),(195,155),(380,15),(380,155),(565,85)]
    svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 735 235" role="img"><title>'+escape(port[j-1][4].split(':')[0])+'</title><rect width="735" height="235" fill="#f1f6f9"/>'
    svg+='<path fill="none" stroke="#118397" stroke-width="3" d="M160 115L195 45H380M160 115L195 185H380M530 45L565 115L530 185"/>'
    for (x,y),label in zip(cells,labels,strict=True):
        svg+=f'<rect x="{x}" y="{y}" width="150" height="60" rx="12" fill="#153b59"/><text fill="white" font-size="15" font-family="sans-serif" text-anchor="middle" x="{x+75}" y="{y+35}">{escape(label)}</text>'
    write(folder(8)+'/'+ident('FIG',j)+'.svg',svg+'</svg>')
doc(8,'# Functional drawings · conceptual only\n\nThird campaign · [Opposed gauge schematic](G3-opposed.svg) · [Load sensitivity](../06_Technical_Development/round3/opposed.md)\n\nSecond campaign · [Stationary gauge schematic](M4-sector.svg) · [Mechanical study](../06_Technical_Development/round2/foot.md)\n\nRead the first campaign diagrams left to right. Branches show coupled observations or controls, never approved process sequences.\n\n'+'\n\n'.join(f"## {link(ident('INV',4*j-3))} · {port[j-1][4].split(':')[0]}\n\n![{ident('FIG',j)}]({ident('FIG',j)}.svg)" for j in range(1,11)))
html=(ROOT/'dashboard/index.html').read_text()
for asset in ('data.js','app.js'):
    js=(ROOT/'dashboard'/asset).read_text().replace('</script','<\\/script')
    html=html.replace(f'<script src="{asset}"></script>',f'<script>{js}</script>')
write('dashboard/Airframe.html',html)
