"""ข้อ 33 — จุดที่ไม่อยู่บนระนาบ z + y − 2x = 14: (1, 7, 8) gives 13 (option 2). The answer is the tuple of points off the plane.

``solve`` substitutes; ``check`` measures the distance |n • p − e|/|n| with numpy.
"""

import numpy as np

POINTS = {1: (0.0, 7.0, 7.0), 2: (1.0, 7.0, 8.0), 3: (-1.0, 7.0, 5.0), 4: (1.0, 9.0, 7.0), 5: (-7.0, 0.0, 0.0)}
PARAMS = {"e": 14.0}
ANSWER = (2,)
VARIANTS = [{"e": 13.0}, {"e": 0.0}, {"e": 12.0}]


def solve(e=14.0):
    return tuple(k for k, (x, y, z) in POINTS.items() if z + y - 2 * x != e)


def check(e=14.0):
    n = np.array([-2.0, 1.0, 1.0])
    return tuple(k for k, p in POINTS.items() if abs(np.dot(n, p) - e) / np.linalg.norm(n) > 1e-12)
