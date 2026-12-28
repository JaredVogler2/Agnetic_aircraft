"""S2-SIM-01. Synthetic clear annulus optics, no material or release criteria."""
from itertools import product
from math import exp, log, sqrt

# Concentric radii in mm. No real part dimensions.
BOSS, SPLIT, RIM = 3.0, 4.0, 5.0
NEAR, FAR = 3.1, 4.1  # probe offsets, mm from center of an opaque mock boss


def lengths(offset):
    """Inner and outer optical path lengths on one complete chord."""
    if not BOSS <= offset < RIM:
        raise ValueError("probe blocked by boss or outside specimen")
    total = 2 * sqrt(RIM**2 - offset**2)
    inner = 2 * sqrt(max(0.0, SPLIT**2 - offset**2))
    return inner, total - inner


def optical_depth(offset, inner, outer):
    if min(inner, outer) < 0:
        raise ValueError("extinction must be nonnegative")
    a, b = lengths(offset)
    return a * inner + b * outer


def invert(t_near, t_far):
    """Two straight collimated rays, no scatter, refraction or bypass."""
    if not (0 < t_near <= 1 and 0 < t_far <= 1):
        raise ValueError("invalid transmission")
    a, b = lengths(NEAR)
    outer = -log(t_far) / lengths(FAR)[1]
    inner = (-log(t_near) - b * outer) / a
    if inner < -1e-12:
        raise ValueError("inconsistent transmission")
    return max(0.0, inner), outer


def radial(inner, outer):
    """Normalized incident exposure needed for unity at boss in ideal slab model."""
    return exp(inner * (SPLIT - BOSS) + outer * (RIM - SPLIT))


def experiment():
    for inner, outer in product((0.1, 0.3, 0.5), repeat=2):
        near = optical_depth(NEAR, inner, outer)
        far = optical_depth(FAR, inner, outer)
        inferred = invert(exp(-near), exp(-far))
        ideal = radial(*inferred)
        simple = exp(near * (RIM - BOSS) / sum(lengths(NEAR)))
        # Bias after normalization. A reciprocal bypass is invisible to a direction swap.
        bypass = radial(*invert(exp(-near) + 0.01, exp(-far) + 0.01))
        yield dict(inner=inner, outer=outer, one_way=exp(near),
                   opposed=exp(near / 2), radial=radial(inner, outer),
                   two_chords=ideal, one_chord=simple, bypass=bypass,
                   # Unsampled narrow defect with extra optical depth ln(2).
                   hidden=ideal / (radial(inner, outer) * 2))


if __name__ == "__main__":
    cases = list(experiment())
    print("S2-SIM-01   normalized exposures except hidden (delivered fraction)")
    print(" ".join(cases[0]))
    for case in cases:
        print(" ".join(f"{x:.4f}" for x in case.values()))
    for key in ("one_chord", "two_chords", "bypass"):
        frac = [case[key] / case["radial"] for case in cases]
        print(f"{key}: range {min(frac):.4f}–{max(frac):.4f}, "
              f"below unity {sum(x < 1-1e-10 for x in frac)}/{len(frac)}")
    print(f"Mean two-chord input {sum(x['two_chords'] for x in cases)/len(cases):.4f}")
    print(f"Fixed worst-case radial input {max(x['radial'] for x in cases):.4f}")
