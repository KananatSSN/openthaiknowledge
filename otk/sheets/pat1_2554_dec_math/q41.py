"""ข้อ 41 — sin θ = a/r, cos θ = b/r with r² = a² + b². The equation becomes (b/a)⁴ + (a/b)⁴ = 2, so a = b. 27 + ¼ = 27.25.

The expression is (p·a/b)³ + (b/(q·a))². ``check`` looks for the a/b that closes the gap in the printed equation."""
import math
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2}
ANSWER = Fraction(109, 4)
TOL = 1e-5
VARIANTS = [{'p': 2}, {'q': 5}, {'p': 1, 'q': 3}]


def solve(p, q):
    return p ** 3 + Fraction(1, q * q)


def check(p, q):
    def gap(a):                                          # b = 1
        t = math.atan(a)
        return abs((math.cos(t) / a) ** 4 + math.sin(t) ** 4 - math.sin(2 * t) / (a * (a * a + 1)))
    best = min((k / 100 for k in range(5, 1000)), key=gap)
    lo, hi = best - 0.02, best + 0.02
    for _ in range(80):
        u, v = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, v) if gap(u) < gap(v) else (u, hi)
    a = (lo + hi) / 2
    assert gap(a) < 1e-9
    return round((p * a) ** 3 + (1 / (q * a)) ** 2, 6)
