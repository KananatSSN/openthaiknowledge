"""ข้อ 23 — 3 gives u = −v/2. 2 gives 5u = 6v and 5 gives u = v, the same direction; 1 depends on a; 4 is not parallel.

``check`` solves each relation for u with a given v."""
from fractions import Fraction as F

PARAMS = {'c': F(3, 2)}                         # cv = v − u
ANSWER = '3'
VARIANTS = [{'c': F(1, 2)}]


def solve(c=F(3, 2)):
    return '3' if c > 1 else 'ไม่มี'


def check(c=F(3, 2)):
    v = (2, 3)
    us = ([tuple(2 * F(x) / (a + 1) for x in v) for a in (-3, 0, 2)], [tuple(F(6 * x, 5) for x in v)], [tuple((1 - c) * x for x in v)], [(4, -6)], [v])
    ok = []
    for i, U in enumerate(us, 1):
        if all(u[0] * v[1] == u[1] * v[0] and u[0] * v[0] + u[1] * v[1] < 0 for u in U):
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
