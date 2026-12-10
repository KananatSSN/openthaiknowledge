"""ข้อ 4.4 (printed 4.2 ค) — the inverse of x under addition mod 1: 0 for x = 0, 1 − x for 0 < x < 1.

The answer is the inverse at x = 0, 0.3, 0.7. ``check`` finds y on a fine grid with x ∗ y = 0 (exact for these grid points).
"""

from ._mod1 import op

PARAMS = {"xs": (0.0, 0.3, 0.7)}
ANSWER = (0.0, 0.7, 0.3)
VARIANTS = [{"xs": (0.5, 0.125, 0.0)}, {"xs": (0.9, 0.2, 0.6)}, {"xs": (0.05, 0.95, 0.45)}]
TOL = 1e-9


def solve(xs=(0.0, 0.3, 0.7)):
    return tuple(0.0 if x == 0 else 1 - x for x in xs)


def check(xs=(0.0, 0.3, 0.7)):
    grid = [i / 1000 for i in range(1000)]
    return tuple(min(grid, key=lambda y, x=x: min(op(x, y), 1 - op(x, y))) for x in xs)
