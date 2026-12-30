"""ข้อ 27 — PQ is 3/2 of the side, so CD = 2/3 and 4 + 9 = 13.

``check`` cuts a pentagon with coordinates; pq is the length PQ."""
from fractions import Fraction
from math import cos, hypot, pi, sin

PARAMS = {'pq': 1}
ANSWER = 13
VARIANTS = [{'pq': 2}]


def solve(pq=1):
    r = Fraction(2 * pq, 3)
    return r.numerator ** 2 + r.denominator ** 2


def check(pq=1):
    a, b, c, d, e = ((cos(pi / 2 + 2 * pi * k / 5), sin(pi / 2 + 2 * pi * k / 5)) for k in range(5))
    y = (a[1] + c[1]) / 2                                       # the level of M; AN is vertical
    assert abs(c[1] - d[1]) < 1e-12

    def cut(p, q):
        t = (y - p[1]) / (q[1] - p[1])
        assert 0 < t < 1
        return p[0] + t * (q[0] - p[0])
    r = Fraction(hypot(c[0] - d[0], c[1] - d[1]) / abs(cut(b, c) - cut(d, e)) * pq).limit_denominator(1000)
    return r.numerator ** 2 + r.denominator ** 2

