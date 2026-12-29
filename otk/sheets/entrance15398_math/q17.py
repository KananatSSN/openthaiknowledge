"""ข้อ 17 — |u/|u| − v/|v||² = 2 − 2 cos θ.

``check`` draws pairs of vectors at known angles."""
from math import cos, hypot, pi, sin

PARAMS = {'s': -1}                              # u/|u| + s·v/|v|
ANSWER = '1'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '1' if s == -1 else '3'              # 2 + 2 cos θ for the sum


def check(s=-1):
    ok = {'1', '2', '3', '4'}
    for t in (0.3, 1.2, 2, pi):
        u, v = (3 * cos(0.4), 3 * sin(0.4)), (5 * cos(0.4 + t), 5 * sin(0.4 + t))
        q = [x / hypot(*u) + s * y / hypot(*v) for x, y in zip(u, v)]
        w = (q[0] ** 2 + q[1] ** 2) / 2
        for i, o in enumerate((1 - w, 1 + w, -1 + w, -1 - w), 1):
            if abs(o - cos(t)) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok))
