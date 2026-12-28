"""Offline CX4 bench planning. Generates randomized blanks and separate synthetic settings.
No measurements, aircraft tolerances or test results. Run from the project root.
"""
from itertools import product
from pathlib import Path
from random import Random
from math import radians, tan
import csv

ROOT=Path(__file__).resolve().parents[1]
METHODS=('scale and event log','captured marker','marker and proof fork')
FAULTS=('missing left contact','missing right contact','stuck witness','left recapture',
        'partial reset','late creep','uncoupled follower','reversed insert','frame opened',
        'marker rebound during disengagement')


def cases():
    rows=[]
    # Values in hundredths of a synthetic mm, as in CX4-007.
    for value,state,yaw,operator,rep in product((280,295,300,305,320),('locked','opposed'),
                                             ('+/-','-/+'),('A','B'),(1,2,3)):
        rows.append((value,state,yaw,operator,rep,'none'))
    for fault,value in product(FAULTS,(280,320)):
        rows.append((value,'opposed','+/-','A',1,fault))
    rng=Random(787)
    order=list(product(rows,METHODS))
    rng.shuffle(order)
    for i,((v,state,yaw,op,rep,fault),method) in enumerate(order,1):
        yield (f'K{i:03}',method,op),(f'{v/100:.2f}',state,yaw,rep,fault)


def write(dest=None):
    dest=dest or ROOT/'07_Experiments_and_Simulations'
    observer,settings=dest/'C4-observer.csv',dest/'C4-settings.csv'
    if observer.exists() or settings.exists():
        print('Existing worksheets preserved. To generate new blanks, use a fresh directory.')
        return
    with observer.open('x',newline='') as out, settings.open('x',newline='') as key:
        blank=csv.writer(out,lineterminator='\n')
        setup=csv.writer(key,lineterminator='\n')
        blank.writerow(('trial','method','operator','observed left','observed right','valid pairing',
                        'displayed outcome','reason','seconds including recovery','notes'))
        setup.writerow(('trial','target mm','reset','yaw signs','replicate','fault to introduce',
                        'independent left','independent right','reference uncertainty','dwell','reversal speed'))
        for label,conditions in cases():
            blank.writerow((*label,*(['']*7)))
            setup.writerow((label[0],*conditions,*(['']*5)))


def retention():
    """Illustrative injected shifts of the captured marker, in hundredths of a mm."""
    for name,early,late,common in [('undisturbed',0,0,0),('release rebound',28,0,0),
                                   ('late creep',0,28,0),('common shift',0,0,28)]:
        apparent=280+early+late+common
        # Deliberately use a common shift of both marker and window relative to the work.
        raw=apparent>306
        once=raw and abs(early)<=2
        continuous=once and abs(early+late)<=2
        yield name,apparent,raw,once,continuous


if __name__=='__main__':
    import sys
    write(Path(sys.argv[1]) if len(sys.argv)>1 else None)
    print('Yaw example',2.8+2*50*tan(radians(0.15)))
    print(*retention(),sep='\n')
