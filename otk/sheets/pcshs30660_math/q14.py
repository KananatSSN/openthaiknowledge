"""ข้อ 1.14 — at the crossing on L the angles above the line are a, 5x and the vertical angle 2x, so a = 180 − 7x; at M the
line meets the parallel making 5x + 40 with 180 − 2x, so x = 20, a = 40 and b = 2x = 40: a + b = 80.

The answer is a + b. Angles are read from the figure as the transcript describes it. ``check`` places the lines in coordinates and
bisects x."""

PARAMS = {'top': 5, 'low': 2, 'k': 5, 'c': 40}
ANSWER = 80.0
VARIANTS = [{'c': 26}, {'top': 4}, {'k': 4, 'c': 54}]
TOL = 1e-6


def solve(top=5, low=2, k=5, c=40):
    x = (180 - c) / (k + low)
    a = 180 - (top + low) * x
    b = low * x
    return a + b


def check(top=5, low=2, k=5, c=40):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        cc = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, cc))))

    def build(x):
        P = (0.0, 0.0)
        d1 = (math.cos(math.radians(low * x)), math.sin(math.radians(low * x)))       # line 1, upper ray
        d2 = (math.cos(math.radians((low + top) * x)), math.sin(math.radians((low + top) * x)))
        Q = (-d1[0] * 5 / d1[1], -5.0)                    # line 1 meets M: y = −5
        return P, d2, Q

    g = lambda x: ang(build(x)[2], (build(x)[2][0] - 1, -5.0), build(x)[0]) - (k * x + c)
    lo, hi = 0.1, 179.0 / (low + top)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) > 0 else (lo, m)
    P, d2, Q = build(lo)
    a = ang(P, (-1.0, 0.0), d2)
    b = ang(Q, (Q[0] + 1, -5.0), P)
    return a + b
