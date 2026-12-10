"""ข้อ 34 — cosine ของมุมระหว่างระนาบ 8x − y + 4z = 10 และ 4x + 4y − 7z + 4 = 0: n₁ • n₂ = 32 − 4 − 28 = 0, so 0.

``check`` measures the angle between the planes' in-plane directions perpendicular to their line of intersection.
"""

import math

import numpy as np

PARAMS = {"n1": (8.0, -1.0, 4.0), "n2": (4.0, 4.0, -7.0)}
ANSWER = 0.0
VARIANTS = [{"n2": (1.0, 0.0, 0.0)}, {"n1": (1.0, 1.0, 0.0)}, {"n1": (0.0, 0.0, 1.0), "n2": (0.0, 1.0, 1.0)}]
TOL = 1e-9


def solve(n1=(8.0, -1.0, 4.0), n2=(4.0, 4.0, -7.0)):
    return abs(sum(a * b for a, b in zip(n1, n2))) / math.sqrt(sum(a * a for a in n1) * sum(b * b for b in n2))


def check(n1=(8.0, -1.0, 4.0), n2=(4.0, 4.0, -7.0)):
    a, b = np.array(n1), np.array(n2)
    line = np.cross(a, b)
    w1, w2 = np.cross(line, a), np.cross(line, b)
    return round(abs(float(np.dot(w1, w2))) / float(np.linalg.norm(w1) * np.linalg.norm(w2)), 12)
