"""ข้อ 23 — 3(sin x cos y − cos x sin y) = 2(sin x cos y + cos x sin y) gives tan x = 5 tan y: 5³ = 125.

3 and 2 are ``p`` and ``q``. ``check`` takes a y and finds x by bisection."""
import math
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2}
ANSWER = 125
TOL = 1e-6
VARIANTS = [{'p': 2, 'q': 1}, {'p': 5, 'q': 3}, {'p': 5}]


def solve(p, q):
    return Fraction(p + q, p - q) ** 3


def check(p, q):
    y = 0.4
    g = lambda x: p * math.sin(x - y) - q * math.sin(x + y)
    lo, hi = y, math.pi / 2
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) < 0 else (lo, x)
    return math.tan(lo) ** 3 / math.tan(y) ** 3
