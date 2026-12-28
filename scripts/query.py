"""Search text or trace the shortest undirected connection between two IDs."""
import argparse,json
from pathlib import Path
from collections import deque
db=json.loads((Path(__file__).resolve().parents[1]/'data/graph.json').read_text())
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('term')
parser.add_argument('target',nargs='?')
args=parser.parse_args()
if args.target:
    if args.term not in db or args.target not in db:parser.error('Unknown record ID')
    q=deque([[args.term]])
    visited={args.term}
    while q:
        path=q.popleft()
        if path[-1]==args.target:
            for k in path:print(k,db[k]['title'])
            break
        for n in db[path[-1]]['links']:
            if n not in visited:
                visited.add(n)
                q.append(path+[n])
    else:parser.error('No path')
else:
    for k,x in db.items():
        if args.term.casefold() in (k+' '+x['title']+' '+x['body']).casefold(): print(k,x['title'])
