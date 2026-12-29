"""ข้อ 30 — D and E are the feet of the heights: AD = (u · v/|v|²)v and AE = (u · v/|u|²)u, and DE = AE − AD.

``check`` finds the feet by bisection in several triangles."""
from math import hypot

PARAMS = {'turn': False}                        # ED in place of DE
ANSWER = '1'
VARIANTS = [{'turn': True}]


def solve(turn=False):
    return 'ไม่มี' if turn else '1'


def check(turn=False):
    def foot(p, w):                             # the point tw nearest to p
        def g(t):
            return (p[0] - t * w[0]) * w[0] + (p[1] - t * w[1]) * w[1]
        lo, hi = -50.0, 50.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) > 0 else (lo, m)
        return lo * w[0], lo * w[1]
    ok = {'1', '2', '3', '4'}
    for u, v in (((4, 1), (1, 3)), ((5, -2), (2, 2)), ((-3, 1), (1, 4))):
        D, E = foot(u, v), foot(v, u)
        w = (E[0] - D[0], E[1] - D[1])
        if turn:
            w = (-w[0], -w[1])
        c, a, b = u[0] * v[0] + u[1] * v[1], hypot(*u), hypot(*v)
        for i, (p, s) in enumerate(((2, -1), (2, 1), (1, -1), (1, 1)), 1):
            o = [c * (x / a ** p + s * y / b ** p) for x, y in zip(u, v)]
            if abs(o[0] - w[0]) + abs(o[1] - w[1]) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or 'ไม่มี'
