"""NS3-004. Passive valve analogue and trace transfer counterexample.

Dimensionless only. No aircraft parameters, crack prediction or test limits.
Run with python3 scripts/round3_systems.py. Standard library only.
"""
from math import cos, pi
from itertools import product
from statistics import median


def run(force, stiffness, branch, dt, trace=None):
    """Two unit masses, positive springs and damping, unilateral seat/open stop."""
    x = v = y = u = 0.0
    coupling = 0.36
    loss = 0.0
    counts = [0, 0]
    armed = [False, True]
    loads = []
    for i, f in enumerate(force):
        # When replaying, prescribe the reference total load at the flap.
        load = f + coupling*(y-x) if trace is None else trace[i]
        loads.append(load)
        u += dt * (-branch**2*y - .12*u + coupling*(x-y))
        v += dt * (load - stiffness*x - .15*v)
        y += dt*u
        x += dt*v
        if x > .2:
            armed[0] = True
        if x < .8:
            armed[1] = True
        if x < 0 or x > 1:
            stop = int(x > 1)
            if armed[stop]:
                counts[stop] += 1
                armed[stop] = False
            loss += .5*(1-.25**2)*v*v
            v *= -.25
            x = float(stop)
    return sum(counts), loss, loads


def study(dt):
    rows = []
    for w, b in product((.6, .8, 1., 1.2, 1.4), (.5, .8, 1.1, 1.4)):
        force = [.5-.8*cos(w*i*dt) for i in range(round(24*pi/(w*dt)))]
        ref = run(force, 1., b, dt)
        assert run(force, 1., b, dt, ref[2])[:2] == ref[:2]
        for k in (.7, .9, 1.1, 1.3):
            live = run(force, k, b, dt)
            replay = run(force, k, b, dt, ref[2])
            rows.append((w, b, k, live[0], replay[0], live[1], replay[1]))
    return rows


if __name__ == '__main__':
    for dt in (.01, .005, .0025):
        rows = study(dt)
        errors = [r[3]-r[4] for r in rows]
        print(f'dt {dt} | {len(rows)} pairs | replay under/equal/over counts',
              sum(e > 0 for e in errors), errors.count(0), sum(e < 0 for e in errors))
        print('Max absolute count discrepancy', max(map(abs, errors)))
        print('Median absolute impact loss discrepancy',
              round(median(abs(r[5]-r[6]) for r in rows), 4))
        print('Total live and replay contacts', sum(r[3] for r in rows),
              sum(r[4] for r in rows))
        same = [r for r in rows if r[3] == r[4]]
        selected = [max(same, key=lambda r: abs(r[5]-r[6])),
                    max(rows, key=lambda r: abs(r[3]-r[4])),
                    next(r for r in rows if r[:3] == (.8, .5, 1.1))]
        for r in selected:
            print('drive, branch, k, live count, replay count, live loss, replay loss',
                  *(round(v, 4) for v in r))
