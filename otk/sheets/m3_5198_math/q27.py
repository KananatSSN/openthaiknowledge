"""ข้อ 27 — base 6, height 4: slant height 5, so the total area is 36 + 4·(6·5/2) = 96 (option 4).

The answer is the total area for side s and height h. ``check`` sums the faces from coordinates."""

PARAMS = {'s': 6, 'h': 4}
ANSWER = 96
VARIANTS = [{'s': 10, 'h': 12}, {'s': 16, 'h': 6}, {'s': 8, 'h': 3}]
TOL = 1e-9


def solve(s=6, h=4):
    import math
    v = s * s + 2 * s * math.hypot(s / 2, h)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(s=6, h=4):
    import numpy as np
    apex = np.array([0.0, 0.0, h])
    c = [np.array(p) for p in ((s / 2, s / 2, 0.0), (-s / 2, s / 2, 0.0), (-s / 2, -s / 2, 0.0), (s / 2, -s / 2, 0.0))]
    side = sum(np.linalg.norm(np.cross(c[i] - apex, c[(i + 1) % 4] - apex)) / 2 for i in range(4))
    v = float(side + s * s)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
