"""ข้อ 35 — the left limit at 3 is 1, so 3a + 10 = 1 and a = −3; f(−9) + f(−3) + f(3) = −1/2 + 0 + 1 = 0.5.

The break is at ``p`` and the constant is ``q``; the offsets are ±2p. ``check`` reads the left limit numerically and
finds a by making the two sides meet."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 10}
ANSWER = Fraction(1, 2)
TOL = 1e-6
VARIANTS = [{'q': 13}, {'p': 2, 'q': 9}, {'p': 5, 'q': 11}]


def solve(p, q):
    a = Fraction(1 - q, p)
    f = lambda x: (p - abs(x)) / (p - x) if x < p else a * x + q
    return f(a - 2 * p) + f(a) + f(a + 2 * p)


def check(p, q):
    left = lambda x: (p - abs(x)) / (p - x)
    limit = left(p - 1e-9)
    lo, hi = -100.0, 100.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if a * p + q < limit else (lo, a)
    f = lambda x: left(x) if x < p - 1e-9 else lo * x + q
    return f(lo - 2 * p) + f(lo) + f(lo + 2 * p)
