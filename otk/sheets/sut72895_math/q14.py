"""ข้อ 14 — proj_v u = (u•v/|v|²)v for u = ⟨2, −1, 3⟩, v = ⟨4, −1, 2⟩: (15/21)v = ⟨20/7, −5/7, 10/7⟩."""

import math  # noqa: F401

import numpy as np

from ._vec import cross, dot, scale, sub  # noqa: F401

PARAMS = {"u": (2.0, -1.0, 3.0), "v": (4.0, -1.0, 2.0)}
ANSWER = (20 / 7, -5 / 7, 10 / 7)
VARIANTS = [{"u": (1.0, 1.0, 1.0)}, {"v": (0.0, 2.0, 5.0)}, {"u": (-2.0, 1.0, 4.0), "v": (1.0, -3.0, 2.0)}]


def _proj(a, b):
    a, b = np.array(a), np.array(b)
    return (a @ b) / (b @ b) * b


def _heron(p1, p2, p3):
    a, b, c = (float(np.linalg.norm(np.subtract(x, y))) for x, y in ((p1, p2), (p2, p3), (p3, p1)))
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def solve(u=(2.0, -1.0, 3.0), v=(4.0, -1.0, 2.0)):
    return scale(dot(u, v) / dot(v, v), v)


def check(u=(2.0, -1.0, 3.0), v=(4.0, -1.0, 2.0)):
    return tuple(float(c) for c in _proj(u, v))
