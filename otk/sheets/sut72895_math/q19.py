"""ข้อ 19 — u • (w × v) for u = 3i + 2j + k, v = i + j + 2k, w = i + 3j + 3k: 9. The check takes a determinant."""

import math  # noqa: F401

import numpy as np

from ._vec import cross, dot, scale, sub  # noqa: F401

PARAMS = {"u": (3.0, 2.0, 1.0), "v": (1.0, 1.0, 2.0), "w": (1.0, 3.0, 3.0)}
ANSWER = 9.0
VARIANTS = [{"u": (1.0, 0.0, 0.0)}, {"w": (2.0, -1.0, 1.0)}, {"v": (0.0, 4.0, 1.0)}]


def _proj(a, b):
    a, b = np.array(a), np.array(b)
    return (a @ b) / (b @ b) * b


def _heron(p1, p2, p3):
    a, b, c = (float(np.linalg.norm(np.subtract(x, y))) for x, y in ((p1, p2), (p2, p3), (p3, p1)))
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def solve(u=(3.0, 2.0, 1.0), v=(1.0, 1.0, 2.0), w=(1.0, 3.0, 3.0)):
    return dot(u, cross(w, v))


def check(u=(3.0, 2.0, 1.0), v=(1.0, 1.0, 2.0), w=(1.0, 3.0, 3.0)):
    return float(np.linalg.det(np.array([u, w, v])))
