"""Add campaign reports without renumbering the original screen."""
from hashlib import sha256
import re


def add_studies(root, entries, records, add, number, prefix, earlier):
    edition = 'round'+str(number)
    folder = root / '06_Technical_Development' / edition
    known = {r['url']: k for k,r in records.items() if 'url' in r}
    files = {file+'.md':prefix+'-'+tag for tag,file,*_ in entries}
    if set(files) != {x.name for x in folder.glob('*.md')}:
        raise ValueError(f'Register every report in data/{edition}.psv')
    for tag, name, status, targets, action in entries:
        file = name+'.md'
        raw = (folder/file).read_text()
        title = raw.splitlines()[0].lstrip('# ').split(' · ',1)[-1]
        links = targets.split()
        local = {}
        for label, url in re.findall(r'\[([^\]]+)\]\(([^)]+)\)', raw):
            if not url.startswith('https://'):
                if url in files:
                    local[url]='#'+files[url]
                    links.append(files[url])
                elif url in earlier:
                    local[url]='#'+earlier[url]
                    links.append(earlier[url])
                elif url.startswith('../../dashboard/index.html#'):
                    local[url]='#'+url.split('#')[-1]
                else:
                    path=((folder/url).resolve().relative_to(root)).as_posix()
                    local[url]='https://github.com/JaredVogler2/Agnetic_aircraft/blob/main/'+path
                continue
            if url not in known:
                match = re.fullmatch(r'https://patents.justia.com/patent/((?:RE)?\d+)',url)
                identifier = 'PAT-US'+match[1] if match else 'CIT-'+sha256(url.encode()).hexdigest()[:12]
                add(identifier,label,('Round two' if number==2 else 'Round three')+' · see the linked report for examined passages, comparison and limits.\n\n'+url,status='Investigating',url=url)
                known[url]=identifier
            links.append(known[url])
        add(files[file],title,raw,links,status,local=local,action=action,source=file)
    return {'../'+edition+'/'+file: tag for file,tag in files.items()}


def compile_round(root, entries, third, records, add):
    earlier=add_studies(root,entries,records,add,2,'LAB',{})
    add_studies(root,third,records,add,3,'R3',earlier)
    add('QUE-NX3','Test eight loose specimens against both controls',
        'First bound noise across pressings and choose a response without ceiling effects. Compare four, eight and sixteen at equal budget and equal cycles.',
        ['R3-NX3','R3-NM3','DEC-0013'],'Queued',priority=99)
    add('QUE-G3','Look for independent evidence of marker slip',
        'Require one measured sequential task before building. Compare recorded free readings with coupled readings. Test both common errors and direction-specific faults.',
        ['R3-IP3','R3-G3','R3-GR3'],'Queued',priority=85)
    add('REJ-G3','Force-coupled agreement','An engaged linkage can turn a veto into apparent agreement. Reopen only with measured isolation.',
        ['R3-G3','R3-GR3','DEC-0012'],'Rejected')
    records['LAB-C4']['update']='R3-IP3'
    records['LAB-C4']['links'].append('R3-IP3')
    records['BRF-0787']['local']={'round2.md':'https://github.com/JaredVogler2/Agnetic_aircraft/blob/main/00_Executive_Summary/round2.md'}
    records['BRF-0787']['local']['round3.md']='https://github.com/JaredVogler2/Agnetic_aircraft/blob/main/00_Executive_Summary/round3.md'
    for decision, targets in [('DEC-0008',['LAB-T2','LAB-A2']),('DEC-0009',['LAB-M4','LAB-C2']),('DEC-0010',['LAB-C4','LAB-CB2'])]:
        records[decision]['links'].extend(targets)
    add('QUE-C2','Challenge the drawing handoff on synthetic revisions',
        'Check the physical dependency independently. Compare to an independent checklist and a table recording each locator release and reseating. Record the permitted travel separately.',
        ['LAB-C2','LAB-CX2','LAB-C4','LAB-CB2','SRC-0024'],'Queued',priority=95)
    add('QUE-M4','Screen the stationary gauge on mock hardware',
        'First document a relevant seating error and compare clean and reseat. Then compare a single fork, mapped gauge and dual readout on a blind rig before miniaturization.',
        ['LAB-M4','LAB-M2','LAB-M3X'],'Queued',priority=90)
    for k in ['A2','T2','R2']:
        record=records['LAB-'+k]
        add('REJ-'+k,record['title'],record['action'],[record['id']],'Rejected')
    # Preserve previous ratings as history. Update operational priorities separately.
    for code, study in [('0006','A2'),('0001','S2'),('0005','C2')]:
        job=records['QUE-'+code]
        report=records['LAB-'+study]
        job['links'].append(report['id'])
        job['body']=report['action']
        if study=='A2':
            job['priority']=0
            job['status']='Dormant'
    for k in ('INV-0021','REV-ASM','DEV-0006','CMP-0006','REV-TEC','REV-SEA'):
        report='T2' if k=='REV-TEC' else 'S2' if k=='REV-SEA' else 'A2'
        entry=records[k]
        entry['links']=list(dict.fromkeys(entry['links']+['LAB-'+report]))
        entry['update']='LAB-'+report
        if k!='REV-SEA':
            entry['status']='Superseded'
            if not entry['body'].startswith('#'):
                entry['body']='Initial screen superseded. See LAB-'+report+' before considering development.\n\n'+entry['body']
