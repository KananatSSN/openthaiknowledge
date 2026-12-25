"""ข้อ 39 — 9b² = 8ac and b = 2ac/(a + c) give (a + c)²/(ac) = 9/2, so a/c + c/a = 2.5.

``m`` are the 2, 3 and 4. ``check`` finds a for c = 1 by bisection."""
from fractions import Fraction

PARAMS = {'m': (2, 3, 4)}
ANSWER = Fraction(5, 2)
VARIANTS = [{'m': (1, 3, 2)}, {'m': (1, 2, 2)}, {'m': (3, 5, 4)}]


def solve(m):
    return Fraction(4 * m[1] ** 2, m[0] * m[2]) - 2


def check(m):
    g = lambda a: m[0] * a * m[2] - (m[1] * 2 * a / (a + 1)) ** 2
    lo, hi = 1.0, 1e4
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if g(a) < 0 else (lo, a)
    return lo + 1 / lo
