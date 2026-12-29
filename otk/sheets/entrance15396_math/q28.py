"""ข้อ 28 — The curve is y = x² + 1; x² + x⁴ = 2 gives x = ±1, y = 2.

``check`` walks round the circle and looks for the crossings."""
from math import cos, pi, sin, sqrt

PARAMS = {'cx': 0}                              # the centre (cx, 1)
ANSWER = '1'
VARIANTS = [{'cx': 2}]


def solve(cx=0):
    return '1' if cx == 0 else 'ไม่มี'            # from (2, 1) both crossings have 0 < x ≤ 1


def check(cx=0):
    def point(t):
        return cx + sqrt(2) * cos(t), 1 + sqrt(2) * sin(t)

    def g(t):
        x, y = point(t)
        return y - (x * x + 10 - 3 ** 2)       # slope 2x through (3, 10)
    q = set()
    for k in range(4000):
        a, b = (k + 0.3) * pi / 2000, (k + 1.3) * pi / 2000
        if g(a) * g(b) < 0:
            x, y = point((a + b) / 2)
            q.add((1 if x > 0 else 2) if y > 0 else (4 if x > 0 else 3))
    return {(1, 2): '1', (1, 4): '2', (2, 3): '3', (3, 4): '4'}.get(tuple(sorted(q)), 'ไม่มี')
