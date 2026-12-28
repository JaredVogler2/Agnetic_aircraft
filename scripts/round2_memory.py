"""C4. Ordered locator reset experiment. Synthetic integer tenths of a tick."""
from itertools import product
from collections import Counter

NOMINAL, REQUIRED = 40, 30


def lower(nominal, play, reach, reset):
    """Equal adverse play per end. Symmetric positions and a relative travel bound."""
    if min(play, reach, reset) < 0:
        raise ValueError('Expected nonnegative limits')
    return nominal - 2*play - min(2*reach, reset)


def observe(events):
    """Ideal paired gauge. Each tuple supplies phase, edge coordinate and witness.
    A release between seats is mandatory in this particular mock process.
    """
    stage='left'
    worst=None
    for phase, coordinate, witnessed in events:
        if witnessed is not True or phase!=stage:
            return None
        if phase=='left':
            if type(coordinate) is not int:
                return None
            hold=coordinate
            stage='release'
        elif phase=='release':
            stage='right'
        else:
            if type(coordinate) is not int:
                return None
            gap=hold-coordinate
            worst=gap if worst is None else min(worst,gap)
            stage='left'
    return worst if stage=='left' else None


def run():
    counts=Counter()
    shifts=range(-10,11,5)
    for a,b,c,d,play in product(shifts,shifts,shifts,shifts,(0,3,6)):
        # Two ordered pairs. Same adverse end play deliberately visited each time.
        pairs=((520+a-play,480+b+play),(520+c-play,480+d+play))
        events=[e for x,y in pairs for e in
                (('left',x,True),('release',None,True),('right',y,True))]
        truth=min(x-y for x,y in pairs)
        pooled=min(x for x,_ in pairs)-max(y for _,y in pairs)
        same=NOMINAL-2*play
        paired=observe(events)
        counts['runs']+=1
        counts['observed shortfall']+=truth<REQUIRED
        counts['same position misses']+=same>=REQUIRED>truth
        counts['same position false holds']+=same<REQUIRED<=truth
        counts['pooled false holds']+=pooled<REQUIRED<=truth
        counts['paired errors vs observed']+=paired!=truth
        counts['unseen shortfall if full reset allowed']+=(
            lower(NOMINAL,play,10,20)<REQUIRED<=truth)
    return dict(counts)


if __name__=='__main__':
    print(run())
