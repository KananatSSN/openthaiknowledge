"""ข้อ 30 — a square base of side 36 with lateral edges 30 gives slant height 24, so the area is 36² + 4·(36·24/2) = 3024 (option 1).

The answer is the total area for side s and lateral edge e. ``check`` builds the pyramid in coordinates."""

PARAMS = {'s': 36, 'e': 30}
ANSWER = 3024
VARIANTS = [{'e': 40}, {'s': 10, 'e': 13}, {'s': 16, 'e': 17}]
TOL = 1e-9
NOTE = 'Equal base sides with equal lateral edges force a square base (a rhombus inscribed in a circle).'


def solve(s=36, e=30):
    import math
    v = s * s + 2 * s * math.sqrt(e * e - (s / 2) ** 2)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(s=36, e=30):
    import math
    import numpy as np
    H = math.sqrt(e * e - 2 * (s / 2) ** 2)
    apex = np.array([0.0, 0.0, H])
    c = [np.array(p) for p in ((s / 2, s / 2, 0.0), (-s / 2, s / 2, 0.0), (-s / 2, -s / 2, 0.0), (s / 2, -s / 2, 0.0))]
    assert all(abs(np.linalg.norm(apex - p) - e) < 1e-9 for p in c)
    v = float(s * s + sum(np.linalg.norm(np.cross(c[i] - apex, c[(i + 1) % 4] - apex)) / 2 for i in range(4)))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
