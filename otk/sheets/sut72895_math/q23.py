"""ข้อ 23 — มุมระหว่างระนาบ M₁: 2x − 3y + 2z = 11 และ M₂ (ตั้งฉากกับเส้นตรงทิศ ⟨2, 3, 3⟩): the angle between the
normals ⟨2, −3, 2⟩ and ⟨2, 3, 3⟩, cos θ = 1/√374, θ ≈ 1.5191 rad — not among the options (π/2 is the nearest).

``check`` measures the angle between the planes' traces: it takes the dihedral angle from points on both planes
along a line perpendicular to their intersection.
"""

import math

import numpy as np

PARAMS = {"n1": (2.0, -3.0, 2.0), "n2": (2.0, 3.0, 3.0)}
ANSWER = math.acos(1 / math.sqrt(374))
VARIANTS = [{"n2": (1.0, 0.0, 0.0)}, {"n1": (1.0, 1.0, 0.0)}, {"n1": (0.0, 0.0, 1.0), "n2": (0.0, 1.0, 1.0)}]
TOL = 1e-9
NOTE = "The key leaves this item blank; the angle is arccos(1/√374) ≈ 1.519 rad, not among the options (π/2 is the nearest)."


def solve(n1=(2.0, -3.0, 2.0), n2=(2.0, 3.0, 3.0)):
    d = sum(a * b for a, b in zip(n1, n2))
    c = abs(d) / math.sqrt(sum(a * a for a in n1) * sum(b * b for b in n2))
    return math.acos(c)


def check(n1=(2.0, -3.0, 2.0), n2=(2.0, 3.0, 3.0)):
    a, b = np.array(n1), np.array(n2)
    line = np.cross(a, b)
    w1 = np.cross(line, a)  # in plane 1, perpendicular to the intersection
    w2 = np.cross(line, b)
    t = float(np.arctan2(np.linalg.norm(np.cross(w1, w2)), np.dot(w1, w2)))
    return min(t, math.pi - t)
