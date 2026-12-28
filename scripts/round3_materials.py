"""NM3-005. Synthetic crossed coupon diagnostics. No aircraft properties or limits."""
from fractions import Fraction
from itertools import product


def cell_means(grid, position_effect, interaction=0, invert_a=False,
               ceiling=None, missing=None):
    """Use arbitrary response units. A and B are binary preparation routes."""
    if len(grid) not in (2, 4):
        raise ValueError("expected a two- or four-position rail")
    labels = (0, 1) if len(grid) == 2 else (1, 0, 0, 1)
    groups = {(a, b): [] for a, b in product(range(2), repeat=2)}
    for i, j in product(range(len(grid)), repeat=2):
        if (i, j) == missing:
            raise ValueError("unoccupied station: no contrast")
        a, b = labels[i] ^ int(invert_a), labels[j]
        value = 100 - 4*a - 4*b + interaction*a*b + position_effect(grid[i], grid[j])
        groups[a, b].append(value if ceiling is None else min(ceiling, value))
    return {k: sum(map(Fraction, v))/len(v) for k, v in groups.items()}


def contrast(grid, *args, **kwargs):
    means = cell_means(grid, *args, **kwargs)
    return means[1, 1] - means[1, 0] - means[0, 1] + means[0, 0]


def demo():
    rail = (-3, -1, 1, 3)
    powers = [(i, d-i) for d in range(4) for i in range(d+1)]
    for i, j in powers:
        assert contrast(rail, lambda x, y: x**i*y**j, -6) == -6
    print("Cubic or lower monomials checked:", len(powers))
    plane = lambda x, y: -2*x*y
    print("Two positions, no interaction, saddle:", contrast((-1, 1), plane))
    print("Four positions, no interaction, saddle:", contrast(rail, plane))
    print("Four positions, real joint penalty, saddle:", contrast(rail, plane, -6))
    fourth = lambda x, y: Fraction(-x*x*y*y, 8)
    forward = contrast(rail, fourth)
    reverse = contrast(rail, fourth, invert_a=True)
    print("Stable quartic field, forward, reversed, average:", forward, reverse,
          (forward+reverse)/2)
    changed = contrast(rail, lambda x, y: -fourth(x, y), invert_a=True)
    print("Reversed quartic field, paired average:", (forward+changed)/2)
    print("No spatial bias, no interaction, response capped at 96:",
          contrast(rail, lambda x, y: 0, ceiling=96))
    try:
        contrast(rail, plane, missing=(0, 1))
    except ValueError as error:
        print(error)
    else:
        raise AssertionError("a missing station must inhibit computation")


if __name__ == "__main__":
    demo()
