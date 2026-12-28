"""NX3. Balanced eight-position alternative to the full array. Exact arithmetic."""
from fractions import Fraction
from itertools import combinations, product

GRID=(-3,-1,1,3)
PAIRS=list(product((0,1),repeat=2))
FULL=tuple(product(GRID, repeat=2))
SITES=tuple((x,y) for x,y in FULL if abs(x)!=abs(y))


def labels(x,y,reverse=False):
    if (x,y) not in SITES:
        raise ValueError('not a selected station')
    return int((x>0) != reverse),int((y>0) == (abs(y)==1))


def contrast(field,interaction=0,reverse=False,points=SITES):
    if set(points)!=set(SITES) or len(points)!=8:
        raise ValueError('expected eight distinct occupied stations')
    total=0
    for x,y in points:
        a,b=labels(x,y,reverse)
        value=100-4*a-4*b+interaction*a*b+field(x,y)
        total+=value if a==b else -value
    return Fraction(total,2)


def old_layout_subsets():
    # Fixed outer/inner labels, same number k in each group, equal within-group weights.
    blocks=[[p for p in FULL if (int(abs(p[0])==3),int(abs(p[1])==3))==ab] for ab in PAIRS]
    for k in range(1,5):
        ok=tried=0
        for groups in product(*(combinations(block,k) for block in blocks)):
            tried+=1
            ok+=all(sum((1 if a==b else -1)*sum(x**i*y**(d-i) for x,y in group)
                        for (a,b),group in zip(PAIRS,groups))==0
                    for d in range(1,4) for i in range(d+1))
        yield k,tried,ok


if __name__=='__main__':
    print('Old sites per group, subsets, meeting all cubic conditions')
    print(*old_layout_subsets())
    for p in SITES:
        print(p,labels(*p),labels(*p,reverse=True))
    for d in range(5):
        print('degree',d,[int(contrast(lambda x,y:x**i*y**(d-i))) for i in range(d+1)])
    print('interaction error from a row offset',
          contrast(lambda x,y: int(x>0)))
