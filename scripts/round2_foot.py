"""M3-003. Single stationary sector, synthetic dimensions and errors only."""
from math import sqrt
from random import Random

MODES = ("short", "single", "mapped", "two spans", "two + tilt")
STATIONS = (-2, -1, 0, 1, 2, -.5, .5)
N = 4000


def residuals(z):
    """Land residual, and signed disagreement between scaled rocker angles."""
    far_left, near_left, land, near_right, far_right = z
    near = land - (near_left + near_right) / 2
    far = land - (far_left + far_right) / 2
    return (4*near - far)/3, (far_right-far_left)-2*(near_right-near_left)


def sample(rng, case, shifted=False):
    # Nominal spacing s = 2 mm. Heights in micrometers.
    q = rng.uniform(-40, 40)
    m = rng.uniform(-60, 60)
    cubic = rng.uniform(-1.5, 1.5) if shifted else 0
    quartic = rng.uniform(-1, 1) if shifted else 0
    def height(x):
        p = x + rng.gauss(0, .02 if shifted else .005)
        return m*p + q*p*p + cubic*p**3 + quartic*p**4 + rng.gauss(0, 4)
    z = [height(x) for x in STATIONS]
    for i, x in enumerate(STATIONS):
        if ((case == 'land' and x == 0) or
            (case == 'patch' and abs(x) <= .6) or
            (case == 'broad' and abs(x) <= 1.1) or case == 'film' or
            (case == 'far speck' and x == 2)):
            z[i] += 30
    z0 = z[2]
    short = z0 - (z[5]+z[6])/2
    single = z0 - (z[1]+z[3])/2
    mapped = single + q + rng.gauss(0, 2)
    even, odd = residuals(z[:5])
    dual = max(abs(even), abs(odd)*sqrt(70/36/10))
    return [abs(short), abs(single), abs(mapped), abs(even), dual]


def trial(n=N):
    rng = Random(78731)
    training = [sample(rng, 'clean') for _ in range(n)]
    gates = [sorted(col)[int(.99*n)-1] for col in zip(*training)]
    rows={}
    for shifted in (False,True):
        for case in ('clean','land','patch','broad','film','far speck'):
            cases=[sample(rng,case,shifted) for _ in range(n)]
            rows[shifted,case]=[sum(v>g for v in col) for col,g in zip(zip(*cases),gates)]
    return gates,rows


if __name__=='__main__':
    gates,rows=trial()
    print(MODES)
    print('Gates', [round(g,2) for g in gates])
    for key,counts in rows.items():
        print(key,counts)
