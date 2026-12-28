"""A2-0003. Three-station synthetic coupon experiment, Python standard library.

Run python3 scripts/round2_assembly.py. No aircraft measurements or limits.
Lengths in micrometres, forces in N. The target is the free center gap.
"""
from math import sqrt
from random import Random
from statistics import mean

U = (1, 1, 1)
E = (0, 1, 0)
Q = (1, -2, 1)
METHODS = {"repeat": U, "center": E, "balanced": (0.5, -1, 0.5)}
SEED = 787
N_TRAIN = 2000
N_TEST = 1000


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def coupon(rng, shifted=False):
    """Random local geometry, compliance diagonal, shared compliance, bedding stiffness."""
    base = rng.uniform(12, 50)
    tilt = rng.uniform(-6, 6)
    gap = (base - tilt, base + rng.uniform(-10, 10), base + tilt)
    local = tuple(rng.uniform(1, 6) for _ in U)
    shared = rng.uniform(3, 5) if shifted else rng.uniform(0.5, 3)
    bed = tuple(rng.uniform(0.15, 1.5) for _ in U)
    return gap, local, shared, bed


def loaded(sample, force):
    """Exact active-set solution. Negative separation means elastic compression."""
    g, d, a, k = sample
    # The common closure x is a * sum(F_i - R_i).
    # R_i = max(0, (x - t_i)/(d_i + 1/k_i)), where t_i = g_i - d_i*F_i.
    t = [gi - di*fi for gi, di, fi in zip(g, d, force)]
    w = [1/(di + 1/ki) for di, ki in zip(d, k)]
    num, den = sum(force), 1/a
    for i in sorted(range(3), key=t.__getitem__):
        if num / den <= t[i]:
            break
        num += w[i]*t[i]
        den += w[i]
    x = num/den
    return tuple(ti - x + di*wi*max(0, x-ti) for ti, di, wi in zip(t, d, w))


def protocol(sample, pattern, noise):
    """Two common-mode scans and two scans in a second direction, same peak pad excursion."""
    scans = []
    for direction in (U, pattern):
        for sign in (-1, 1):
            z = loaded(sample, [3 + sign*v for v in direction])
            scans.append(tuple(y+n for y, n in zip(z, noise[len(scans)])))
    return scans


def features(scans):
    """Identical regression basis for each protocol. No hidden contact labels."""
    x = [1.]
    for a, b in zip(scans[::2], scans[1::2]):
        for lo, hi in zip(a, b):
            m, slope = (lo+hi)/40, (lo-hi)/10
            x += [m, slope, max(m, 0), m*slope, slope*slope]
    return x


def data(seed, n, shifted=False, bias=0.):
    rng = Random(seed)
    for _ in range(n):
        sample = coupon(rng, shifted)
        # Same per-read noise for competing protocols. Unknown fixed center offset.
        noise = [[rng.gauss(0, 0.35)+(bias if i == 1 else 0) for i in range(3)] for _ in range(4)]
        yield sample, noise


def fit(pattern):
    """Ridge regression using normal equations and elimination, unpenalized intercept."""
    size = len(features([[0]*3]*4))
    matrix = [[0.]*(size+1) for _ in range(size)]
    for sample, noise in data(SEED, N_TRAIN):
        x = features(protocol(sample, pattern, noise))
        target = sample[0][1]
        for i, row in enumerate(matrix):
            for j in range(i+1):
                row[j] += x[i]*x[j]
            row[-1] += x[i]*target
    for i in range(size):
        if i:
            matrix[i][i] += 0.1
        for j in range(i):
            matrix[j][i] = matrix[i][j]
    for i, row in enumerate(matrix):
        pivot = row[i]
        assert pivot > 0
        for j in range(i, size+1):
            row[j] /= pivot
        for k, other in enumerate(matrix):
            if k != i:
                factor = other[i]
                for j in range(i, size+1):
                    other[j] -= factor*row[j]
    return [row[-1] for row in matrix]


def errors(weights, shifted=False, bias=0.):
    out = {name: [] for name in METHODS}
    for sample, noise in data(SEED+1, N_TEST, shifted, bias):
        for name, mode in METHODS.items():
            pred = dot(weights[name], features(protocol(sample, mode, noise)))
            out[name].append(abs(pred - sample[0][1]))
    return out


def statistics(values):
    return mean(values), sorted(values)[(95*len(values)+99)//100-1], sum(v > 5 for v in values)


def checks():
    # Same resultant and first moment in the increment.
    assert sum(Q) == dot(Q, (-1, 0, 1)) == 0
    # Verify equilibrium directly, independently of the active-set logic.
    for sample, noise in data(35, 100):
        g, d, a, k = sample
        for f in [(0, 0, 0), (3, 3, 3), (3.5, 2, 3.5), (2.5, 4, 2.5)]:
            z = loaded(sample, f)
            net = [fi-ki*max(0, -zi) for fi, ki, zi in zip(f, k, z)]
            for i in range(3):
                assert abs(z[i]-g[i]+d[i]*net[i]+a*sum(net)) < 1e-9
    # On an entirely open joint the elastic operator is linear.
    linear = ((100, 100, 100), (1, 3, 5), 2, (1, 1, 1))
    def response(v):
        z = loaded(linear, [3+i for i in v])
        z0 = loaded(linear, [3]*3)
        return dot(Q, z0)-dot(Q, z)
    assert abs(response(Q) - response(U) + 3*response(E)) < 1e-10


if __name__ == "__main__":
    checks()
    weights = {name: fit(mode) for name, mode in METHODS.items()}
    print("Case / method / mean abs error (um) / p95 (um) / errors >5 um")
    for case, shift, bias in [("matched", False, 0), ("soft", True, 0), ("offset", False, 4)]:
        results = errors(weights, shift, bias)
        for name, values in results.items():
            mae, p95, count = statistics(values)
            print(f"{case:8} {name:10} {mae:.3f} {p95:.3f} {count}")
        diffs = [x-y for x, y in zip(results["balanced"], results["center"])]
        avg = mean(diffs)
        se = sqrt(sum((d-avg)**2 for d in diffs)/len(diffs)/(len(diffs)-1))
        print(f"Paired mean abs error difference balanced - center: {avg:.3f}, SE {se:.3f}")
