"""ข้อ 17 — f(x) = −(3/2)x² + (7/2)x + 1 and f(x) − x = −(3/2)x² + (5/2)x + 1 ≥ 0 on [0, 2]; the area is −4 + 5 + 2 = 3.

ys are the heights at x = 0, 1, 2. ``check`` adds thin strips of |f(x) − x| using Lagrange's form of f."""
from fractions import Fraction

PARAMS = {'ys': (1, 3, 2)}
ANSWER = 3
TOL = 1e-5
VARIANTS = [{'ys': (3, 3, 5)}, {'ys': (1, 5, 3)}, {'ys': (0, 2, 3)}]


def solve(ys):
    # Simpson's rule is exact for f(x) − x, which keeps one sign on [0, 2] in every version here
    gaps = [y - x for x, y in enumerate(ys)]
    return abs(Fraction(gaps[0] + 4 * gaps[1] + gaps[2], 3))


def check(ys):
    p, q, r = ys
    f = lambda x: p * (x - 1) * (x - 2) / 2 - q * x * (x - 2) + r * x * (x - 1) / 2
    n = 4000
    return sum(abs(f((i + 0.5) * 2 / n) - (i + 0.5) * 2 / n) for i in range(n)) * 2 / n
