"""M4-002. Matched synthetic span selection. No flight measurements or acceptance thresholds."""
from random import Random
from math import sqrt

ROOT2=sqrt(2)
RATIOS=(1.25,ROOT2,1.6,2.,2.5)
CASES=('clean','center','center + two near','center + one near',
       'half transfer','uniform','near only','far only')
N=4000


def geometry(lam):
    """Height output = land - (1+b)*near_mean + b*far_mean."""
    b=1/(lam**2-1)
    sigma=sqrt(1+((1+b)**2+b*b)/2)
    return b,sigma,min(1,b)/sigma


def outputs(z, lam):
    # Order: far left, near left, fixed land, near right, far right
    fl,nl,c,nr,fr=z
    b,sigma,_=geometry(lam)
    h=c-(1+b)*(nl+nr)/2+b*(fl+fr)/2
    # Difference of slopes, converted to equal noise magnitude for a single threshold.
    w=((fr-fl)-lam*(nr-nl))*sigma/sqrt(2*(1+lam*lam))
    return h,w


def samples(rng, case, shifted, n):
    # Same stations ±2 mm for the near pair. Outer reach varies.
    shifts={
        'clean':(0,0,0,0,0), 'center':(0,0,1,0,0),
        'center + two near':(0,1,1,1,0), 'center + one near':(0,1,1,0,0),
        'half transfer':(0,.5,1,.5,0), 'uniform':(1,1,1,1,1),
        'near only':(0,1,0,0,0), 'far only':(1,0,0,0,0)
    }
    for _ in range(n):
        tilt=rng.uniform(-60,60)
        q=rng.uniform(-40,40)
        cubic=rng.uniform(-1.5,1.5) if shifted else 0
        quartic=rng.uniform(-1,1) if shifted else 0
        error=[rng.gauss(0,.02 if shifted else .005) for _ in range(5)]
        noise=[rng.gauss(0,4) for _ in range(5)]
        signals=[]
        for lam in RATIOS:
            z=[]
            for i,x in enumerate((-lam,-1,0,1,lam)):
                p=x+error[i]
                z.append(p*(tilt+p*(q+p*(cubic+p*quartic)))+noise[i]+30*shifts[case][i])
            h,w=outputs(z,lam)
            signals.extend([abs(h),max(abs(h),abs(w))])
        yield signals


def evaluate(n=N):
    rng=Random(4787)
    train=list(samples(rng,'clean',False,n))
    gates=[sorted(col)[int(.99*n)-1] for col in zip(*train)]
    rows={}
    for shifted in (False,True):
        for case in CASES:
            test=list(samples(rng,case,shifted,n))
            rows[shifted,case]=[sum(v>g for v in col) for col,g in zip(zip(*test),gates)]
    return gates,rows


if __name__=='__main__':
    for r in RATIOS:print(r,geometry(r))
    gates,rows=evaluate()
    print('Gates (height, paired) by ratio', [round(v,2) for v in gates])
    for case,counts in rows.items():print(case,counts)
