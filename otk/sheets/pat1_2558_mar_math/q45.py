"""ข้อ 45 — x ≥ 0 would give y = 8 and x = −6, so x < 0: y = 8 + 2x and x + 2y = 10 give x = −6/5, y = 28/5.
20x + 15y = −24 + 84 = 60.

The right sides are ``p`` (> 0) and ``q``. ``check`` takes y from the first equation and finds x by bisection."""
from fractions import Fraction

PARAMS = {'p': 8, 'q': 10}
ANSWER = 60
TOL = 1e-6
VARIANTS = [{'q': 20}, {'q': -5}, {'p': 3, 'q': 1}]


def solve(p, q):
    if q >= 2 * p:
        x, y = q - 2 * p, p
    else:
        x = Fraction(q - 2 * p, 5)
        y = p + 2 * x
        if y < 0:                                        # then |y| + y = 0 and x = q
            x, y = q, p + 2 * q
    return 20 * x + 15 * y


def check(p, q):
    y_of = lambda x: p - abs(x) + x
    lo, hi = -1000.0, 1000.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x + abs(y_of(x)) + y_of(x) < q else (lo, x)
    return 20 * lo + 15 * y_of(lo)
