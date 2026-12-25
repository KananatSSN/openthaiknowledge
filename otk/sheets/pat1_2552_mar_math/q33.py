"""ข้อ 33 — f′ = 2x(2x² − 3) is positive on (−√1.5, 0) and (√1.5, ∞), about 1.22: only (−1, 0) and (2, 3) fit.

3 is ``m``. The answer lists the choices whose two intervals both fit. ``check`` samples f."""
from fractions import Fraction

PARAMS = {'m': 3}
ANSWER = (3,)
VARIANTS = [{'m': 2}, {'m': 8}, {'m': 1}]
CHOICES = (((-3, -2), (2, 3)), ((-3, -2), (1, 2)), ((-1, 0), (2, 3)), ((-1, 0), (1, 2)))


def solve(m):
    r2 = Fraction(m, 2)
    rises = lambda a, b: (a >= 0 and a * a >= r2) or (b <= 0 and a * a <= r2)
    return tuple(i for i, c in enumerate(CHOICES, 1) if all(rises(*p) for p in c))


def check(m):
    f = lambda x: x ** 4 - m * x * x + 7

    def rises(a, b):
        v = [f(a + Fraction(k, 100) * (b - a)) for k in range(101)]
        return all(x < y for x, y in zip(v, v[1:]))
    return tuple(i for i, c in enumerate(CHOICES, 1) if all(rises(*p) for p in c))
