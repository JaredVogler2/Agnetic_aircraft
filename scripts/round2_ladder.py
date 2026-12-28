"""M4-004. Fixed-footprint synthetic comparison, same surface and contact noise.
All thresholds estimated once from clean profiles. No independent physical data.
"""
from math import sqrt
from random import Random

S=sqrt(2)
POSITIONS=(0,-1,1,-S,S,-2,2)
LABELS=('short pair','wide pair','inner','outer','both','both + angle','mapped','mapped outer','mapped all','fit','outer + tilt','wide + tilt')
CASES=('clean','small','mid','large','feather','ramp','wide','uniform','offset','clog')
N=3000


def read(z, map_q):
    c,l,r,m,n,a,b=z
    x,y,w=(l+r)/2,(m+n)/2,(a+b)/2
    h1,h2=c-2*x+y,c-2*y+w
    # Apply identical weighting to the virtual outer and inner sets. Tilt is a second gate.
    angle=(n-m)-S*(r-l)
    angle2=(b-a)-S*(n-m)
    # Ordinary least squares extrapolation of the three means against squared span (1,2,4).
    # Intercept of fitted line equals x + y/2 - w/2.
    return (abs(c-x),abs((3*c-4*x+w)/3),abs(h1),abs(h2),
            max(abs(h1),abs(h2)),max(abs(h1),abs(h2),sqrt(3.5/6)*max(abs(angle),abs(angle2))),
            abs(c-x+map_q),abs(c-w+4*map_q),
            max(abs(c-x+map_q),abs(c-y+2*map_q),abs(c-w+4*map_q)),abs(c-x-y/2+w/2),
            max(abs(h2),sqrt(3.5/6)*abs(angle2)),
            max(abs((3*c-4*x+w)/3),sqrt(70/360)*abs((b-a)-2*(r-l))))


def lift(case, x):
    # Point contacts. x is a multiple of 2 mm. Hypothetical transfer, not chip mechanics.
    radius={'small':.6, 'mid':1.2, 'large':1.7, 'wide':2.2}
    if case in radius:
        return 30.*(abs(x)<radius[case])
    if case=='feather':return 30.*max(0,1-abs(x)/2)
    if case=='ramp':return 30.*max(0,1-x*x/4)
    if case=='uniform':return 30.
    if case=='offset':return 30.*(abs(x-.55)<.95)
    if case=='clog':return 30.*(x==S)
    if case=='clean':return 0.
    raise ValueError(case)


def generate(rng, n, case, shifted):
    dist=[lift(case,x) for x in POSITIONS]
    for _ in range(n):
        slope,q=rng.uniform(-60,60),rng.uniform(-40,40)
        u,v=(rng.uniform(-1.5,1.5),rng.uniform(-1,1)) if shifted else (0,0)
        z=[]
        for j,step in zip(POSITIONS,dist):
            p=j+rng.gauss(0,.02 if shifted else .005)
            z.append(step+p*(slope+p*(q+p*(u+p*v)))+rng.gauss(0,4))
        yield read(z,q+rng.gauss(0,2))


def evaluate(n=N):
    rng=Random(78704)
    train=list(generate(rng,n,'clean',False))
    gates=[sorted(col)[int(.99*n)-1] for col in zip(*train)]
    rows={}
    for shifted in (False,True):
        for case in CASES:
            trial=list(generate(rng,n,case,shifted))
            rows[shifted,case]=[sum(v>t for v in col) for col,t in zip(zip(*trial),gates)]
    return gates,rows


if __name__=='__main__':
    gates,rows=evaluate()
    print(LABELS)
    print([round(g,2) for g in gates])
    for k,row in rows.items():print(k,row)
