"""NP3-004. Discrete ray shadows on a flat surrogate. No aircraft data."""
from math import tan, radians

PITCH = 0.1  # synthetic mm per pixel along and across the strip
LEVEL = 0.1  # assumed opaque step in mm
WIDTH = 140
START, STOP = 30, 110
ANGLES = (10, 20)


def section(thickness=LEVEL, hollow=False):
    return [thickness if START <= i < STOP and not (hollow and 45 <= i < 95)
            else 0 for i in range(WIDTH)]


def shade(profile, angle):
    """Return shadowed pixel indices for light arriving from the left."""
    slope = tan(radians(angle))
    horizon = float('-inf')
    shadowed = set()
    for i, height in enumerate(profile):
        altitude = height + i * slope * PITCH
        if altitude < horizon:
            shadowed.add(i)
        horizon = max(horizon, altitude)
    return shadowed


def shadows(profile):
    return tuple(shade(p, a) for a in ANGLES for p in (profile, profile[::-1]))


def classify(before, after, witness, rows):
    # At every sampled section require a flat initial scene, a visible positive
    # control, both new outward shadows, and no new internal shadow edges.
    if any(shadows(before)) or min(map(len, shadows(witness))) < 2:
        return 'review'
    for j in rows:
        if shadows(after(j)) != shadows(witness):
            return 'review'
    return 'shape'


def main():
    flat, step, thin = section(0), section(), section(.025)
    cases = [
        ('intact analogue', flat, lambda j: step, step),
        ('empty location', flat, lambda j: flat, step),
        ('flat printed likeness', flat, lambda j: flat, step),
        ('pre-existing raised feature', step, lambda j: step, step),
        ('parallel edge remnants', flat, lambda j: section(hollow=True), step),
        ('1 mm missing segment', flat, lambda j: flat if 11 <= j < 21 else step, step),
        ('loose equal-height decoy', flat, lambda j: step, step),
        ('thin intact analogue', flat, lambda j: thin, thin),
    ]
    print('10 and 20 degree shadows, left/right pixels', list(map(len, shadows(step))))
    print('case | every 25th row | all 100 rows')
    results = []
    for name, before, after, witness in cases:
        modes = tuple(classify(before, after, witness, range(0, 100, stride))
                      for stride in (25, 1))
        results.append(modes)
        print(name, *modes, sep=' | ')
    assert results[0] == results[6] == ('shape', 'shape')
    assert results[5] == ('shape', 'review')
    assert all(results[i] == ('review', 'review') for i in (1, 2, 3, 4, 7))


if __name__ == '__main__':
    main()
