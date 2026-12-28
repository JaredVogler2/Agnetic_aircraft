"""G3. Synthetic length errors, integer hundredths of a bench mm. No production limits."""
from itertools import product
from fractions import Fraction

M = 300
U = 3
TRUTHS = (280, 295, 300, 305, 320)
# Biases on independently docked readings A and B, an extra rail displacement,
# and displacement of a rail marker relative to its own reference window.
FAULTS = {
    'clean':                  (0, 0, 0, 0),
    'first path slips':       (28, 0, 0, 28),
    'second path slips':      (0, 28, 0, 0),
    'carrier walks':          (0, 0, 28, 0),
    'common edge error':      (28, 28, 0, 0),
    'opposite errors':        (28,-28, 0, 28),
    'two positive errors':    (28, 25, 0, 28),
}


def checks(a,b):
    # A reading exactly at the guarded threshold is held.
    return (a > M+U, a+b > 2*(M+U), min(a,b) > M+U,
            min(a,b) > M+U and abs(a-b) <= 2*U)


def grid():
    result={}
    for name,(da,db,carrier,marker) in FAULTS.items():
        errors=[0]*6
        holds=[0]*6
        for actual,ea,eb in product(TRUTHS, range(-U,U+1), range(-U,U+1)):
            a,b=actual+ea+da,actual+eb+db
            # Earlier rail follows the first path plus rail motion.
            rail=a+carrier
            # Ideal fork follows the rail and detects relative marker motion only.
            fork=rail>M+U and abs(marker)<=2
            for i,indicated in enumerate((rail>M+U, fork, *checks(a,b))):
                if actual<M and indicated:
                    errors[i]+=1
                if actual>M and not indicated:
                    holds[i]+=1
        result[name]=(errors,holds)
    return result


def loaded(u,v,r):
    """Equilibrium with ratio r of coupling to local stiffness, exact arithmetic."""
    r=Fraction(r)
    if r<0:
        raise ValueError("Stiffness ratio must be nonnegative")
    gap=Fraction(u-v)/(1+2*r)
    mean=Fraction(u+v,2)
    return mean+gap/2,mean-gap/2


def coupled_grid():
    # One channel healthy, one with unconstrained positive shift of 0.01 to 0.50.
    # Same .03 healthy error and .06 difference budget for all methods.
    for r in (0,Fraction(1,4),1,2,4,8):
        false=[0]*3
        holds=[0]*3
        for t,err,shift in product((280,295,305,320),range(-U,U+1),range(1,51)):
            u,v=t+shift,t+err
            a,b=loaded(u,v,r)
            agrees=abs(a-b)<=2*U
            outcomes=(agrees and min(a,b)>M+U,
                      agrees and min(a,b)>M+U+r*2*U,
                      min(u,v)>M+U)
            for i,ok in enumerate(outcomes):
                false[i]+=ok and t<M
                holds[i]+=not ok and t>M
        yield r,false,holds


if __name__=='__main__':
    for tag,(wrong,held) in grid().items():
        print(tag,wrong,held)
    for row in coupled_grid():
        print('coupling, wrong, held',*row)
