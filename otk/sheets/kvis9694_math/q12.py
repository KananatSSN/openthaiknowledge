"""ข้อ 2.7 — n equilateral triangles turned about their common centroid by 120°/n make a 3n-pointed star; its outline has 3n tips of 60° and
3n notches of 300° − 120°/n, so the outside angle at a notch is x = 60° + 120°/n (120° for the 6-point star). 15 points: n = 5, x = 84°.

The answer is x. ``check`` builds two neighbouring triangles, intersects their edges at the notch and measures the angle there.
"""

import math

PARAMS = {"P": 15}
ANSWER = 84.0
VARIANTS = [{"P": 6}, {"P": 9}, {"P": 30}]
TOL = 1e-9


def solve(P=15):
    return 60 + 360 / P


def check(P=15):
    n = P // 3
    step = 2 * math.pi / P

    def pt(a):
        return (math.cos(a), math.sin(a))

    t0, v0 = pt(math.pi / 2), pt(math.pi / 2 + 2 * math.pi / 3)                 # triangle 0: tip and the vertex to its left
    t1, v1 = pt(math.pi / 2 + step), pt(math.pi / 2 + step - 2 * math.pi / 3)   # triangle 1: next tip and the vertex to its right
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = t0, v0, t1, v1
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    N = (x1 + a * (x2 - x1), y1 + a * (y2 - y1))
    u, v = (t0[0] - N[0], t0[1] - N[1]), (t1[0] - N[0], t1[1] - N[1])
    ang = math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
    return ang if n >= 1 else None
