"""Deterministic counterexamples. All quantities synthetic, no acceptance limits."""
from itertools import product
from math import exp

def gap():
    # target unloaded gap 300 um, force levels in arbitrary rig units
    rows=[]
    for slope,slip,bias,drift in product([0,20,60],[0,35],[0,55],[0,15]):
        def read(f,down=False):
            return 300+bias-slope*f+down*(slip+drift)
        a,b,c=read(1),read(2),read(1,True)
        h=c-a-drift
        rows.append(dict(slope=slope,slip=slip,bias=bias,drift=drift,
                         loop=abs(h)>25,dual=abs(h)>25 or abs(a-b)>25,
                         unsafe=abs(a-300)>30 or slip>25))
    return rows

def ledger():
    # review when modeled debit >= budget, or evidence incomplete for guarded policy
    for hours,current,hidden,gap,weak in product([8,24,48],[.02,.12],[0,.08],[False,True],[False,True]):
        observed=hours*current*(.5 if gap else 1)
        yield dict(timer=hours>=24,logged=observed>=4,guard=gap or observed>=4,
                   unsafe=hours*(current+hidden)>=(2 if weak else 4))

def report():
    out=['# Synthetic stress tests','', 'Run python3 scripts/build.py to reproduce. Cartesian cases are equally counted counterexamples, never event probabilities. Flags mean hold for review. No connection to aircraft or approved limits.','']
    for title,rows,keys in [('SIM-0006 • witness bridge',gap(),['loop','dual']),('SIM-0011 • reserve bookkeeping',list(ledger()),['timer','logged','guard'])]:
        out += ['## '+title,'','Rule | Cases | Missed challenges | Unnecessary holds','---|---:|---:|---:']
        for k in keys:
            out.append(f"{k} | {len(rows)} | {sum(r['unsafe'] and not r[k] for r in rows)} | {sum(not r['unsafe'] and r[k] for r in rows)}")
        out+=['']
    out+=['Gap grid uses an unloaded target of 300 μm, offsets 0/55 μm, slope 0/20/60 μm per force unit, slip 0/35 μm, independently known fixture drift 0/15 μm. A challenge means first reading off target by >30 μm or slip >25 μm. Loop flags corrected return difference >25 μm. Dual also flags a drop >25 μm from force 1 to 2. Ideal drift subtraction favors both rules. A constant bias remains invisible. Real joints may require a loaded target instead.','',
    'Ledger grid uses 8/24/48 h, recorded demand 0.02/0.12 A, hidden demand 0/0.08 A, complete/half intervals and available budget 2/4 Ah. Timer flags at 24 h. Logged flags at 4 Ah. Guard also flags known gaps. Challenge means actual demand reaches available budget. Unknown extra loads and weak cells still evade review. No modeling of battery chemistry or voltage.','',
    '## SIM-0001 • cure rate envelope','','Assume an isothermal single activated step. No exotherm, diffusion, adhesion or vitrification. Rate relative to 298 K and hypothetical time for a 3 h baseline.','', 'K | Rate ratio | Hours','---|---:|---:']
    for t in [293,298,301,308,313]:
        rate=exp(6000*(1/298-1/t))
        out.append(f'{t} | {rate:.3f} | {3/rate:.3f}')
    return '\n'.join(out)+'\n'
