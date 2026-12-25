"""ข้อ 31 — with t = √((2x + 3)/(x − 2)): t + 3/t = 4, t = 1 or 3, so x = −5 or x = 3 and a² + b² = 34.

The equation is t + p/t = s. ``check`` scans the printed equation on both parts of the domain."""
import math
from fractions import Fraction

PARAMS = {'p': 3, 's': 4}
ANSWER = 34
TOL = 1e-7
VARIANTS = [{'p': 6, 's': 5}, {'p': 4, 's': 5}, {'p': 12, 's': 7}]


def solve(p, s):
    r = math.isqrt(s * s - 4 * p)
    assert r * r == s * s - 4 * p
    xs = [Fraction(2 * u + 3, u - 2) for u in (Fraction(s - r, 2) ** 2, Fraction(s + r, 2) ** 2)]
    return min(xs) ** 2 + max(xs) ** 2


def check(p, s):
    def g(x):
        t = math.sqrt((2 * x + 3) / (x - 2))
        return t + p / t - s
    roots = []
    for start, sign in ((-1.5, -1), (2.0, 1)):
        xs = [start + sign * (0.0011 + i / 500) for i in range(20000)]
        for a, b in zip(xs, xs[1:]):
            if g(a) * g(b) < 0:
                for _ in range(80):
                    m = (a + b) / 2
                    a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
                roots.append(a)
    return min(roots) ** 2 + max(roots) ** 2
