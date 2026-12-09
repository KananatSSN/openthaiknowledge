"""ข้อ 24 — ปริมาตรทรงเหลี่ยมด้านขนานจาก ⟨2, 0, 1⟩, ⟨−1, 6, 3⟩, u = (5.0, 4.0, 2.0): |a • (b × u)| = 34.

``solve`` expands the triple product by hand; ``check`` takes ``numpy.linalg.det``.
"""

import numpy as np

from otk.sheets.sut72895_math._vec import cross, dot

PARAMS = {"a": (2.0, 0.0, 1.0), "b": (-1.0, 6.0, 3.0), "u": (5.0, 4.0, 2.0)}
ANSWER = 34.0
VARIANTS = [{"u": (1.0, 1.0, 1.0)}, {"a": (1.0, 0.0, 0.0)}, {"b": (0.0, 1.0, 2.0), "u": (3.0, -1.0, 2.0)}]
TOL = 1e-9


def solve(a=(2.0, 0.0, 1.0), b=(-1.0, 6.0, 3.0), u=(5.0, 4.0, 2.0)):
    return abs(dot(a, cross(b, u)))


def check(a=(2.0, 0.0, 1.0), b=(-1.0, 6.0, 3.0), u=(5.0, 4.0, 2.0)):
    return abs(float(np.linalg.det(np.array([a, b, u]))))
