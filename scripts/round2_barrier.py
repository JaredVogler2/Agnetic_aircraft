"""W2-004. Synthetic test of a pressure fixture's ability to hide a compliant path.

Grid flows are conductances normalized to the nominal open slit.
Only demonstration cases, not a defect distribution, allowable or flight test.
"""
from itertools import product
from collections import Counter


def conductance(closure, fraction):
    """Series slit resistance. Fraction of length affected by the pad."""
    if not (0 <= fraction <= 1 and 0 <= closure <= 1):
        raise ValueError("Closure and length fractions must be in [0, 1]")
    if not fraction:
        return 1.
    if closure == 1:
        return 0.
    return 1 / (1 - fraction + fraction / (1 - closure)**3)


def rate(width_mm=1, height_um=50, length_mm=10, dp_pa=100, viscosity=1.8e-5):
    """Ideal slit gas flow in mL/min, weak driving pressure, no entrance correction."""
    return width_mm*(height_um*1e-6)**3 * dp_pa/(12*viscosity*length_mm)*6e7


def classify(loaded, before, after, clear_at=.6):
    """Return suspect, clear of modeled masking, or unresolved. Never a part decision."""
    if min(before, after) <= 0 or abs(before-after) > .05*(before+after):
        return 'hold'
    ratio = 2*loaded/(before+after)
    if ratio > 1.10:
        return 'hold'
    if ratio < .6:
        return 'flag'
    return 'negative' if ratio >= clear_at else 'hold'


def grid():
    # Ratio <0.6 is an arbitrary fixture-distortion challenge. 0.05 to 0.65 including marginal cases.
    for c,span,height,drift,residual,seat in product(
            tuple(i/100 for i in range(5,66,2)),(.1,.4,.8),(.9,1.,1.1),
            (-.08,-.03,0,.03,.08),(0,.1,.35),(-.15,0,.15)):
        g=conductance(c,span)
        truth=g<.6
        # Geometric variation in the slit, time-linear fractional drift, and
        # an independent reseat shift when the whole clamp is released.
        scale=height**3
        def paired(base, clear_at=.6):
            return classify(scale*g,scale*base*(1-drift),scale*base*(1+drift),clear_at)
        yield truth, {
            'Rigid reference only': 'negative', # no force response by construction
            'Loaded vs nominal': classify(scale*g,1,1),
            'Reclamp same slit': paired(1+seat),
            'Local shunt': paired(conductance(residual*c,span)),
            'Reclamp bounded': paired(1+seat, .6/.85),
            'Local shunt bounded': paired(conductance(residual*c,span),.6+.4*.35),
            'Ideal external unloading': paired(1),
        }


def results():
    rows=Counter()
    for truth, outcomes in grid():
        for method, outcome in outcomes.items():
            rows[method,truth,outcome]+=1
    for method in dict.fromkeys(k[0] for k in rows):
        yield method, [rows[method,t,v] for t in (True,False)
                       for v in ('flag','negative','hold')]


if __name__=='__main__':
    print('Open nominal mL/min',rate())
    print('Method | flag / missed / held in challenge | nuisance / negative / held outside')
    for name,values in results():
        print(name,values[:3],values[3:])
    for fraction in (.1,.4,.8):
        print('Half closure at fraction',fraction,'G/G0',conductance(.5,fraction))
