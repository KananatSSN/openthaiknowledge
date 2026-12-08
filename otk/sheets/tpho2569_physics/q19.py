"""Theory 3 b: dimensional analysis of d(quantity) = C rho^p v^q dA; returns (p, q).

target names the left-hand side: "force" (the source: p=1, q=2), "power" or "mass_flow".
"""

from fractions import Fraction
from itertools import product

# (M, L, T) exponents of each left-hand side.
TARGETS = {"force": (1, 1, -2), "power": (1, 2, -3), "mass_flow": (1, 0, -1)}


def solve(target="force"):
    m, length, t = TARGETS[target]
    # rho^p v^q dA: M^p L^(-3p + q + 2) T^(-q)
    p = m
    q = -t
    assert -3 * p + q + 2 == length
    return (p, q)


def check(target="force"):
    # Brute force over small rationals: the unique pair that matches every dimension.
    want = TARGETS[target]
    grid = [Fraction(k, 2) for k in range(-8, 9)]
    hits = [(p, q) for p, q in product(grid, grid) if (p, -3 * p + q + 2, -q) == want]
    assert len(hits) == 1
    return tuple(int(x) for x in hits[0])


PARAMS = {"target": "force"}
VARIANTS = [{"target": "power"}, {"target": "mass_flow"}, {"target": "power"}]
ANSWER = solve(**PARAMS)
