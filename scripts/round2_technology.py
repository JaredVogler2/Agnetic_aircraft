"""T2-003. Normalized passive two-port comparison. Python 3, no dependencies."""
from math import exp
from random import Random

LOADS = (0.0, 0.5, 1.5)
TRIALS = 1500
SEED = 787


def ports(rx, ry, h=0.0, tilt=0.0):
    """Eliminate two uncoupled target current modes, retaining the primary and one loop."""
    atten = (exp(-h), exp(-h-tilt))
    z = (rx + 1j, ry + 1j)

    def reflect(p, q):
        return sum(a*a*b*c/t for a, b, c, t in zip(atten, p, q, z))

    primary = (.35, .35)
    for loop in [(.45, .10), (.10, .45)]:
        yield (reflect(primary, primary), .25 + 1j + reflect(loop, loop),
               (.55 - 1j*reflect(primary, loop))**2)


def invert(changes):
    """Given primary changes from open, recover impedance and held-out residual."""
    a, b, witness = changes
    z = LOADS[1]*b/(a-b)
    error = abs(witness - a*z/(z+LOADS[2]))
    return z, error


def observe(pair, rng, noise, fault=0.0, common=0.0):
    """Eight complex samples per method. Only the passive readout has plug faults."""
    def n():
        return complex(rng.gauss(0, noise), rng.gauss(0, noise))

    def avg(k):
        return sum(n() for _ in range(k))/k

    open_error = avg(2)
    result = []
    for i, (base, z, k2) in enumerate(pair):
        direct = z + avg(4)
        simple = k2/z + avg(3)
        samples = [base + k2/(z+l+(common if not i else 0)
                               +(fault if not i and j == 2 else 0))
                   + n() for j, l in enumerate(LOADS)]
        estimate, error = invert([s-base-open_error for s in samples])
        result.append((direct, simple, estimate, error))
    a, b = result
    contrast = [a[i]-b[i] for i in range(3)]
    # Direct estimate of normalized resistance. Singular at vanishing coupling.
    def loss(z):
        v = z - (.25+1j)
        return -v.real/v.imag

    contrast += [loss(a[i])-loss(b[i]) for i in (0, 2)]
    return contrast, max(a[3], b[3])


def trial(rng, delta, noise, case='normal'):
    # Paired geometries, independent noise. A random direction changes resistance.
    h = rng.uniform(.03, .4)
    tilt = rng.uniform(-.03, .03)
    r = rng.uniform(.08, .12)
    x = rng.randrange(2)
    pair = list(ports(r+x*delta, r+(1-x)*delta, h, tilt))
    if case == "offset":
        # Directional loop X has an unmodeled series resistance for every architecture.
        base, z, k2 = pair[0]
        pair[0] = (base, z+.005, k2)
    return observe(pair, rng, noise, .04 if case == 'witness' else 0,
                   .04 if case == 'common' else 0)


def quantile99(values):
    return sorted(values)[(len(values)*99-1)//100]


def evaluate(noise, count=TRIALS):
    rng = Random(SEED)
    def sample(d, case='normal'):
        return [trial(rng, d, noise, case) for _ in range(count)]

    normal = sample(0)
    gates = [quantile99([abs(x[j]) for x, _ in normal]) for j in range(5)]
    veto = quantile99([e for _, e in normal])
    print(f'noise={noise:g} contrast thresholds', *(f'{v:.6f}' for v in gates),
          f'residual threshold {veto:.6f}')
    print('delta case   direct switched inverse direct-loss inverse-loss veto inverse-after-veto [% flagged]')
    for d, case in [(0, 'normal'), (.06, 'normal'), (.4, 'normal'),
                    (0, 'witness'), (0, 'common'), (0, 'offset')]:
        results = sample(d, case)
        flags = [[abs(v)>g for v, g in zip(x, gates)] + [e>veto] for x, e in results]
        cols = [sum(f[i] for f in flags) for i in range(6)]
        cols.append(sum(f[2] and not f[5] for f in flags))
        print(f'{d:.2f} {case:8}', *(f'{100*t/count:6.2f}' for t in cols))


if __name__ == '__main__':
    for sigma in (.0001, .001):
        evaluate(sigma)
