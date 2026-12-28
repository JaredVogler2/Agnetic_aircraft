"""C3-001. Offline mock drawing handoff. Integer ticks, no aircraft units.

Run python3 scripts/round2_coverage.py [path/to/input.json]. Input schema by example
in data/coverage.json. Unrecognized physical correspondence needs engineering review.
"""
import json
from pathlib import Path
import sys

KEY = ('joint','side','layer','variant')


def key(item):
    return tuple(item[field] for field in KEY)


def bounds(a, b):
    """Worst-case range of a minus b with shared shifts, each in [-1,1]."""
    nominal=a[0]-b[0]
    factors=a[1].keys() | b[1].keys()
    radius=sum(abs(a[1].get(k,0)-b[1].get(k,0)) for k in factors)
    return nominal-radius, nominal+radius


def validate(data):
    """Reject malformed inputs before comparing them, including nonfinite numbers."""
    def name(x):
        return isinstance(x,str) and bool(x.strip())
    def tick(x):
        return type(x) is int
    for group in ('required','pieces'):
        if not isinstance(data.get(group),list):
            raise ValueError('Expected a list of '+group)
        for record in data[group]:
            if not all(name(record.get(k)) for k in (*KEY,'id')):
                raise ValueError('All identifiers must be nonempty strings')
            if group=='required':
                if not all(tick(record.get(k)) for k in ('start','end','overlap')):
                    raise ValueError('Use integer ticks for each requirement')
            else:
                if not tick(record.get('order')):
                    raise ValueError('Expected integer order')
                for end in ('start','end'):
                    v=record.get(end)
                    if not (isinstance(v,list) and len(v)==2 and tick(v[0]) and
                            isinstance(v[1],dict) and all(name(k) and tick(w) for k,w in v[1].items())):
                        raise ValueError('Use integer endpoints and named integer weights')


def check(data):
    """Check a declared ordered chain of distinct physical pieces per obligation."""
    validate(data)
    problems=[]
    scope=set()
    for req in data['required']:
        k=key(req)
        if k in scope or req['start']>=req['end'] or req['overlap']<0:
            raise ValueError('Expected one valid continuous obligation per key')
        scope.add(k)
        parts=sorted((p for p in data['pieces'] if key(p)==k),key=lambda p:p['order'])
        stops={req['start'],req['end']}
        def issue(reason, **info):
            problems.append(dict(requirement=req['id'],reason=reason,**info))
        if not parts:
            issue('missing layer',span=[req['start'],req['end']])
            continue
        if (len({p['id'] for p in parts})!=len(parts) or
            [p['order'] for p in parts]!=list(range(1,len(parts)+1))):
            issue('ambiguous instruction order')
            continue
        if any(p.get('mapped') is not True for p in parts):
            issue('unverified datum or mapping')
            continue
        for p in parts:
            if bounds(p['end'],p['start'])[0]<=0:
                issue('invalid possible extent',piece=p['id'])
            for v in (p['start'][0],p['end'][0]):
                if req['start']<v<req['end']:
                    stops.add(v)
        cuts=sorted(stops)
        for left,right in zip(cuts,cuts[1:]):
            if not any(p['start'][0]<=left and p['end'][0]>=right for p in parts):
                issue('nominal gap',span=[left,right])
        if bounds(parts[0]['start'],[req['start'],{}])[1]>0:
            issue('start at risk',piece=parts[0]['id'])
        if bounds(parts[-1]['end'],[req['end'],{}])[0]<0:
            issue('end at risk',piece=parts[-1]['id'])
        for p,q in zip(parts,parts[1:]):
            if min(bounds(q[s],p[s])[0] for s in ('start','end'))<0:
                issue('possible order reversal',pair=[p['id'],q['id']])
            worst,best=bounds(p['end'],q['start'])
            if worst<req['overlap']:
                issue('splice at risk',pair=[p['id'],q['id']],range=[worst,best],
                      minimum=req['overlap'])
    for p in data['pieces']:
        if key(p) not in scope:
            problems.append(dict(piece=p['id'],reason='unmatched instruction'))
    if not scope:
        problems.append(dict(reason='empty baseline'))
    return problems


if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'data/coverage.json'
    print(json.dumps(check(json.loads(path.read_text())),indent=2))
