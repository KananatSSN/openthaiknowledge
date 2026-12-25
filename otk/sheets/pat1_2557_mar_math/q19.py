"""ข้อ 19 — f = 4/(u + 64/u − 3) with u = x³; the least of u + 64/u is 16 at u = 8, x = 2. So f rises only on (0, 2) and its greatest value
is 4/13: only ข.

64 is ``c``; ``top`` is the 3 of (0, 3) and ``claim`` the 4/13. ``check`` scans f."""
import math
from fractions import Fraction

PARAMS = {'c': 64, 'top': 3, 'claim': Fraction(4, 13)}
ANSWER = 'ข'
VARIANTS = [{'top': 2}, {'claim': Fraction(1, 4)}, {'c': 729, 'claim': Fraction(4, 51)}]


def solve(c, top, claim):
    first = top ** 6 <= c
    second = abs(4 / (2 * math.sqrt(c) - 3) - claim) < 1e-12
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'


def check(c, top, claim):
    f = lambda x: 4 * x ** 3 / (x ** 6 - 3 * x ** 3 + c)
    xs = [top * k / 500 for k in range(1, 501)]
    first = all(f(a) < f(b) for a, b in zip(xs, xs[1:]))
    best = max(f(k / 1000) for k in range(1, 10001))
    return ('ก' if first else '') + ('ข' if abs(best - claim) < 1e-6 else '') or 'ไม่มี'
