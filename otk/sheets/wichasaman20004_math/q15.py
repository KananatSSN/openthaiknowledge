"""ข้อ 15 — the figure: a half-circle on diameter A O B (left to right), chord CD above and parallel to AB, C left, D right.
∠ODC = 30° puts D at 30° above the diameter: D = (5√3, 5), C = (−5√3, 5) for radius 10. AODC has parallel sides
AO = 10 and CD = 10√3 and height 5: area 25(1 + √3).

The answer is the area. ``check`` uses the shoelace formula on the four points."""

import math

PARAMS = {'R': 10, 'angle': 30}
ANSWER = 25 * (1 + math.sqrt(3))
VARIANTS = [{'angle': 45}, {'R': 6, 'angle': 60}, {'angle': 15}]


def solve(R=10, angle=30):
    t = math.radians(angle)
    return (R + 2 * R * math.cos(t)) / 2 * R * math.sin(t)


def check(R=10, angle=30):
    t = math.radians(angle)
    D = (R * math.cos(t), R * math.sin(t))
    C = (-D[0], D[1])
    centre = (0.0, 0.0)
    # ∠ODC between DO and DC
    u, v = (centre[0] - D[0], centre[1] - D[1]), (C[0] - D[0], C[1] - D[1])
    ang = math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
    assert abs(ang - angle) < 1e-9
    pts = [(-R, 0.0), centre, D, C]
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2
