"""ข้อ 17 — the normal at x = a has the slope −(3/2)a^(1/3) and meets the y-axis at a^(2/3) + (3/2)a^(4/3) = 5/2, so a = 1.
N is y = −(3/2)x + 5/2, and (−1, 4) is on it.

``cut`` is the 5/2. The answer is (slope, intercept). ``check`` finds a by bisection with a numerical slope."""
import math
from fractions import Fraction

PARAMS = {'cut': Fraction(5, 2)}
ANSWER = (Fraction(-3, 2), Fraction(5, 2))
TOL = 1e-5
VARIANTS = [{'cut': 8}, {'cut': Fraction(33, 2)}, {'cut': Fraction(7, 8)}]


def solve(cut):
    u = (-1 + math.sqrt(1 + 6 * cut)) / 3                # u = a^(2/3), 3u² + 2u = 2·cut
    return -1.5 * math.sqrt(u), cut


def check(cut):
    f = lambda x: x ** (2 / 3)

    def normal(a):
        h = a * 1e-5
        m = -2 * h / (f(a + h) - f(a - h))
        return m, f(a) - m * a
    lo, hi = 1e-6, 1000.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if normal(a)[1] < cut else (lo, a)
    return normal(lo)
