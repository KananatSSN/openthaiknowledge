"""ข้อ 27 — the slope of (x − 16)² + (x² − ½)² is 4x³ − 32, so x = 2: 196 + 49/4.

``check`` closes in on the least value."""
from fractions import Fraction as F

PARAMS = {'x0': 16}
ANSWER = F(833, 4)
VARIANTS = [{'x0': 2}, {'x0': 54}]


def solve(x0=16):
    x = next(x for x in range(10) if 2 * x ** 3 == x0)
    return (x - x0) ** 2 + (x * x - F(1, 2)) ** 2


def check(x0=16):
    def s2(x):
        return (x - x0) ** 2 + (x * x - 0.5) ** 2
    lo, hi = 0.0, 10.0
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if s2(a) < s2(b) else (a, hi)
    return s2(lo)
