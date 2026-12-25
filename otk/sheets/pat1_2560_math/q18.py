"""ข้อ 18 — for x ≥ 3 the first condition is (x − 3)(x + 5) > 0; for x < 3 it is (x − 3)(x + 1) > 0, x < −1. With 1 < x < 5
only (3, 5) is left.

A is x² + m|x − 3| − 9 > 0 (0 < m < 6) and B is |x − 3| < r. The answer lists the ends of the intervals of A ∩ B in order.
``check`` tests a grid of eighths."""
from fractions import Fraction

PARAMS = {'m': 2, 'r': 2}
ANSWER = (3, 5)
VARIANTS = [{'r': 5}, {'m': 4, 'r': 1}, {'m': 5, 'r': 3}]


def solve(m, r):
    left = (3 - r, m - 3) if 3 - r < m - 3 else ()
    return (*left, 3, 3 + r)


def check(m, r):
    xs = [Fraction(k, 8) for k in range(-80, 121)]
    inside = [x * x + m * abs(x - 3) - 9 > 0 and abs(x - 3) < r for x in xs]
    ends = []
    for i in range(1, len(xs)):
        if inside[i] and not inside[i - 1]:
            ends.append(xs[i - 1])                       # open ends lie on the grid
        if inside[i - 1] and not inside[i]:
            ends.append(xs[i])
    return tuple(ends)
