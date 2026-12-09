"""ข้อ 29 — จุดที่ไม่อยู่บนระนาบ x = (y + z + 1)/2, i.e. 2x − y − z = 1: (2, 1, 1) gives 2 (option 3).

``solve`` substitutes in the printed form; ``check`` measures the distance |n • p − e|/|n| with numpy.
"""

import numpy as np

POINTS = {1: (1.0, 1.0, 0.0), 2: (1.0, 0.0, 1.0), 3: (2.0, 1.0, 1.0), 4: (2.0, 1.0, 2.0), 5: (3.0, 2.0, 3.0)}
PARAMS = {"c": 1.0}
ANSWER = (3,)
VARIANTS = [{"c": 2.0}, {"c": 0.0}, {"c": -1.0}]


def solve(c=1.0):
    return tuple(k for k, (x, y, z) in POINTS.items() if x != (y + z + c) / 2)


def check(c=1.0):
    n = np.array([2.0, -1.0, -1.0])
    return tuple(k for k, p in POINTS.items() if abs(np.dot(n, p) - c) / np.linalg.norm(n) > 1e-12)
