"""ข้อ 21 — |u|² + |v|² = 9 − 4 = 5 and |u + v|² = 5 − 4 = 1.

``check`` finds vectors that fit and measures them."""
from math import hypot, sqrt

PARAMS = {'d': 3, 'dot': -2, 'total': 3}
ANSWER = 'ก'
VARIANTS = [{'total': 5}, {'dot': -1, 'total': 7}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(d=3, dot=-2, total=3):
    s = d * d + 2 * dot
    return _label(s + 2 * dot == 1, s == total)


def check(d=3, dot=-2, total=3):
    # u = (a, 0) and v = (dot/a, y) with |u − v| = d; two values of a
    first = second = True
    for a in (sqrt(2), 1.6):
        y2 = d * d - (a - dot / a) ** 2
        assert y2 >= 0
        u, v = (a, 0), (dot / a, sqrt(y2))
        first = first and abs(hypot(u[0] + v[0], v[1]) - 1) < 1e-9
        second = second and abs(hypot(*u) ** 2 + hypot(*v) ** 2 - total) < 1e-9
    return _label(first, second)
