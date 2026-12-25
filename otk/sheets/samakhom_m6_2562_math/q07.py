"""ข้อ 7 — c × b is perpendicular to b, so a·b = λ|b|²: 2019/673 = 3.

``dot`` and ``b2`` are the 2019 and 673. ``check`` builds a and b, finds λ by bisection and then a vector c."""
import math
from fractions import Fraction

PARAMS = {'dot': 2019, 'b2': 673}
ANSWER = 3
VARIANTS = [{'dot': 10}, {'dot': -8, 'b2': 4}, {'dot': 7, 'b2': 2}]


def solve(dot, b2):
    return Fraction(dot, b2)


def check(dot, b2):
    k = math.sqrt(b2 / 14)
    b = (k, 2 * k, 3 * k)
    a = tuple(dot / b2 * v + w for v, w in zip(b, (2, -1, 0)))         # the extra part is perpendicular to b
    along = lambda t: sum((p - t * q) * q for p, q in zip(a, b))
    lo, hi = -1000.0, 1000.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if along(t) > 0 else (lo, t)
    cross = lambda p, q: (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
    d = tuple(p - lo * q for p, q in zip(a, b))
    c = tuple(v / b2 for v in cross(b, d))
    assert max(abs(p - q) for p, q in zip(cross(c, b), d)) < 1e-6
    return lo
