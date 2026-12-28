"""M4-005 · Unseen width and location at fixed outer reach, competing equal-tip designs."""
from math import sqrt
from random import Random

RATIOS=(1.15,1.25,1.35,sqrt(2),1.5,1.65,1.8,2.,2.25,2.5,3.)
N=4000


def outputs(case, rng, n):
    for _ in range(n):
        # x = 1 is 4 mm. q is the displacement at x=1 in micrometers.
        m,q=rng.uniform(-120,120),rng.uniform(-160,160)
        u,v=(rng.uniform(-12,12),rng.uniform(-16,16)) if case.endswith('*') else (0,0)
        # Radius is 0.4 to 3.8 mm. Center always touches. Offset can cover a far tip.
        radius=rng.uniform(.1,.95)
        location=rng.uniform(-radius,radius)
        error=[rng.gauss(0, .01 if case.endswith('*') else .0025) for _ in range(5)]
        noise=[rng.gauss(0,4) for _ in range(5)]
        def z(i,x):
            p=x+error[i]
            if case.startswith('clean'):
                t=0
            elif case.startswith('round'):
                # A smooth centered bump with the sampled half-height radius.
                t=30*2**(-(x/radius)**2)
            else:
                t=30*(abs(x-location)<radius)
            return p*(m+p*(q+p*(u+p*v)))+noise[i]+t
        f,c,g=z(0,-1),z(2,0),z(4,1)
        row=[]
        for lam in RATIOS:
            l,r=z(1,-1/lam),z(3,1/lam)
            b=1/(lam**2-1)
            h=c-(1+b)*(l+r)/2+b*(f+g)/2
            w=(g-f)-lam*(r-l)
            noise_ratio=sqrt((1+((1+b)**2+b*b)/2)/(2*(1+lam*lam)))
            row.append(max(abs(h), noise_ratio*abs(w)))
        yield row


def compare(n=N):
    rng=Random(74123)
    gates=[sorted(col)[int(.99*n)-1] for col in zip(*outputs('clean',rng,n))]
    rows={}
    for case in ['clean','step','round','clean*','step*','round*']:
        rows[case]=[sum(v>g for v in col) for col,g in zip(zip(*outputs(case,rng,n)),gates)]
    return gates,rows


if __name__=='__main__':
    gates,rows=compare()
    print('ratio threshold',*rows)
    for i,r in enumerate(RATIOS):
        print(round(r,4),round(gates[i],2),*(v[i] for v in rows.values()))
