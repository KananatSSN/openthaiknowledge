"""ข้อ 12 — |u × v| for u = ⟨1, 2, −1⟩, v = ⟨3, 0, 1⟩: u × v = ⟨2, −4, −6⟩, |u × v| = √56."""

import math  # noqa: F401

import numpy as np

from ._vec import cross, dot, scale, sub  # noqa: F401

PARAMS = {"u": (1.0, 2.0, -1.0), "v": (3.0, 0.0, 1.0)}
ANSWER = math.sqrt(56)
VARIANTS = [{"u": (1.0, 1.0, 1.0)}, {"v": (0.0, 2.0, 5.0)}, {"u": (-2.0, 1.0, 4.0), "v": (1.0, -3.0, 2.0)}]


def _proj(a, b):
    a, b = np.array(a), np.array(b)
    return (a @ b) / (b @ b) * b


def _heron(p1, p2, p3):
    a, b, c = (float(np.linalg.norm(np.subtract(x, y))) for x, y in ((p1, p2), (p2, p3), (p3, p1)))
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def solve(u=(1.0, 2.0, -1.0), v=(3.0, 0.0, 1.0)):
    return math.sqrt(dot(cross(u, v), cross(u, v)))


def check(u=(1.0, 2.0, -1.0), v=(3.0, 0.0, 1.0)):
    return float(np.linalg.norm(np.cross(u, v)))
