"""ข้อ 24 — |z − 1| = |z + 2 − i| is the line y = 3x + 2; the least a is the distance from 3 + 3i to it, 8/√10 ≈ 2.53, in (2, 4].

The answer is a. ``check`` minimises the distance along the line numerically."""

PARAMS = {'p': (1, 0), 'q': (-2, 1), 'c': (3, 3)}
ANSWER = 8 / 10 ** 0.5
VARIANTS = [{'c': (0, 0)}, {'q': (-2, 3)}, {'c': (5, -1)}]
TOL = 1e-9


def solve(p=(1, 0), q=(-2, 1), c=(3, 3)):
    import math
    # |z − p| = |z − q|: 2(q − p)·z = |q|² − |p|²
    A, B = 2 * (q[0] - p[0]), 2 * (q[1] - p[1])
    C = q[0] ** 2 + q[1] ** 2 - p[0] ** 2 - p[1] ** 2
    return abs(A * c[0] + B * c[1] - C) / math.hypot(A, B)


def check(p=(1, 0), q=(-2, 1), c=(3, 3)):
    import math
    mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    dirv = (-(q[1] - p[1]), q[0] - p[0])
    f = lambda t: math.dist((mid[0] + t * dirv[0], mid[1] + t * dirv[1]), c)
    lo, hi = -1000.0, 1000.0
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (m1, hi) if f(m1) > f(m2) else (lo, m2)
    return f(lo)
