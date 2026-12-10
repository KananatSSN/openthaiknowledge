"""ข้อ 3 — มุมระหว่างระนาบ x + 2y + 7z = 3 และ −2x + 5y − 5z = −1: the normals give cos = |n₁·n₂|/(|n₁||n₂|) = 27/54 = 1/2, so the
(acute) angle is π/3.

The answer is π/3. ``check`` takes the angle by arctan2 of |n₁ × n₂| and |n₁·n₂| (numpy).
"""

import math

import numpy as np

PARAMS = {"n1": (1.0, 2.0, 7.0), "n2": (-2.0, 5.0, -5.0)}
ANSWER = math.pi / 3
VARIANTS = [{"n1": (1.0, 0.0, 0.0)}, {"n2": (1.0, 1.0, 1.0)}, {"n1": (2.0, -1.0, 3.0), "n2": (0.0, 4.0, 1.0)}]
TOL = 1e-9


def solve(n1=(1.0, 2.0, 7.0), n2=(-2.0, 5.0, -5.0)):
    dot = sum(a * b for a, b in zip(n1, n2))
    return math.acos(abs(dot) / (math.hypot(*n1) * math.hypot(*n2)))


def check(n1=(1.0, 2.0, 7.0), n2=(-2.0, 5.0, -5.0)):
    a, b = np.array(n1), np.array(n2)
    return math.atan2(float(np.linalg.norm(np.cross(a, b))), abs(float(a @ b)))
