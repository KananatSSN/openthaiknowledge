"""ข้อ 25 — มุมระหว่าง L₁ (ทิศ ⟨1, 3, 1⟩) และ L₂ (ทิศ ⟨1, 4, 2⟩): cos⁻¹(15/√231). ``check`` uses numpy and atan2(|d₁ × d₂|, d₁•d₂)."""

import math  # noqa: F401

import numpy as np

from ._vec import cross, dot, scale, sub  # noqa: F401

PARAMS = {"d1": (1.0, 3.0, 1.0), "d2": (1.0, 4.0, 2.0)}
ANSWER = math.acos(15 / math.sqrt(231))
VARIANTS = [{"d1": (1.0, 0.0, 0.0)}, {"d2": (2.0, -1.0, 2.0)}, {"d1": (0.0, 1.0, 1.0), "d2": (1.0, 1.0, 0.0)}]


def _proj(a, b):
    a, b = np.array(a), np.array(b)
    return (a @ b) / (b @ b) * b


def _heron(p1, p2, p3):
    a, b, c = (float(np.linalg.norm(np.subtract(x, y))) for x, y in ((p1, p2), (p2, p3), (p3, p1)))
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def solve(d1=(1.0, 3.0, 1.0), d2=(1.0, 4.0, 2.0)):
    return math.acos(dot(d1, d2) / math.sqrt(dot(d1, d1) * dot(d2, d2)))


def check(d1=(1.0, 3.0, 1.0), d2=(1.0, 4.0, 2.0)):
    return float(np.arctan2(np.linalg.norm(np.cross(d1, d2)), np.dot(d1, d2)))
