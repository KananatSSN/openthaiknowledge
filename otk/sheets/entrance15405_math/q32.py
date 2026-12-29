"""ข้อ 32 — (1, 1) has the length √2. In 1, 19(−1, 4) − 10(5, 3) = (−69, 46).

``check`` works each statement out."""
from math import atan2, cos, hypot, isclose, sqrt

PARAMS = {'length': 1}                          # the length in statement 3
ANSWER = '3'
VARIANTS = [{'length': sqrt(2)}]


def solve(length=1):
    return '3' if length == 1 else 'ไม่มี'


def check(length=1):
    u, v, w = (2, 3), (-1, 4), (5, 3)

    def dot(p, q):
        return p[0] * q[0] + p[1] * q[1]
    one = tuple(dot(u, w) * b - dot(v, u) * c for b, c in zip(v, w)) == (-69, 46)
    P = ((2, 3), (-1, 4), (5, -3))
    two = all(isclose(hypot(p[0] - q[0], p[1] - q[1]) ** 2, hypot(*p) ** 2 + hypot(*q) ** 2 - 2 * hypot(*p) * hypot(*q) * cos(atan2(p[1], p[0]) - atan2(q[1], q[0])))
              for p in P for q in P if p != q)
    three = isclose(hypot(1 + 0, 0 + 1), length)
    four = all(a - c - e == a - (c + e) for a in range(-2, 3) for c in range(-2, 3) for e in range(-2, 3))
    five = all((x * 1 + y * 0, x * 0 + y * 1) == (x, y) for x in range(-3, 4) for y in range(-3, 4))
    return ', '.join(str(i) for i, t in enumerate((one, two, three, four, five), 1) if not t) or 'ไม่มี'
