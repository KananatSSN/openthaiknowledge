"""ข้อ 18 — x = 2 · 30²/2 = 900, y = 2 · 900 · 1.732/4 = 779.4 and z = 2826 − 900 − 779.4 = 1146.6, so y < x < z.

``check`` measures with the corners of the figures; r is the radius."""
from math import cos, pi, sin

PARAMS = {'r': 30}
ANSWER = (900, 779.4, 1146.6)
TOL = 0.05
VARIANTS = [{'r': 20}]


def solve(r=30):
    x, y = r * r, r * r * 1.732 / 2
    return (x, y, 3.14 * r * r - x - y)


def check(r=30):
    def area(pts):
        return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2
    c = (r * cos(2 * pi / 3), r * sin(2 * pi / 3))
    e = (r * cos(5 * pi / 12), r * sin(5 * pi / 12))        # the diagonal of the square, 45° from OC
    f = (c[0] / 2 ** 0.5, c[1] / 2 ** 0.5)
    d = (e[0] - f[0], e[1] - f[1])
    x = 2 * area([(0, 0), d, e, f])
    y = 2 * area([(0, 0), (-r, 0), c])
    return (x, y, 3.14 * r * r - x - y)

