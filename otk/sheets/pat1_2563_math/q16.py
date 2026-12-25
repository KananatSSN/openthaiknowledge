"""ข้อ 16 — f⁻¹(2) = −1 and f(t) = 1 at t = −1/2, so a = 1/2 and 2a + 1 = 2.

f(x) = (1 − x)/(x + 2); u = 2 and v = 1. ``check`` finds both points by bisection on x > −2, where f falls from +∞ to −1."""
from fractions import Fraction

PARAMS = {'u': 2, 'v': 1}
ANSWER = 2
TOL = 1e-8
VARIANTS = [{'u': 5}, {'v': 0}, {'u': Fraction(1, 2), 'v': 3}]


def solve(u, v):
    back = lambda y: Fraction(1 - 2 * y) / (1 + y)
    return 2 * (back(v) - back(u)) + 1


def check(u, v):
    f = lambda x: (1 - x) / (x + 2)

    def at(y):
        lo, hi = -2 + 1e-12, 1e4
        for _ in range(120):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) > y else (lo, m)
        return lo
    return 2 * (at(v) - at(u)) + 1
