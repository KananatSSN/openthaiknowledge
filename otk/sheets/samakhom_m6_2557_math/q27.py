"""ข้อ 27 — the tangents meet half-way, and the area is 2·∫₀² 24t² dt = 2·24·8/3 = 128.

``a`` is the 24 and ``w`` the distance 4 of the points. ``check`` writes the tangents out and uses Simpson's rule."""
from fractions import Fraction

PARAMS = {'a': 24, 'w': 4}
ANSWER = 128
VARIANTS = [{'a': 3}, {'w': 2}, {'a': 1, 'w': 7}]


def solve(a, w):
    return Fraction(a * w ** 3, 12)


def check(a, w):
    f = lambda x: a * x * x + 2014 * x - 2557
    p, q = 2553, 2553 + w
    tangent = lambda t: lambda x: f(t) + (2 * a * t + 2014) * (x - t)
    L, M = tangent(p), tangent(q)
    # where they meet
    m = Fraction(L(0) - M(0), (M(1) - M(0)) - (L(1) - L(0)))
    assert L(m) == M(m)
    part = lambda u, v, line: Fraction(v - u) / 6 * sum(k * (f(x) - line(x)) for k, x in ((1, u), (4, Fraction(u + v) / 2), (1, v)))
    return part(p, m, L) + part(m, q, M)
