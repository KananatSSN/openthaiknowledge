"""ข้อ 20 — proj_v u สำหรับ u = ⟨0, −4, 3⟩, v = ⟨−2, −1, 2⟩: (10/9)v = ⟨−20/9, −10/9, 20/9⟩. ``check``: numpy least squares on v."""

import numpy as np

from otk.sheets.sut72895_math._vec import dot, scale

PARAMS = {"u": (0.0, -4.0, 3.0), "v": (-2.0, -1.0, 2.0)}
ANSWER = (-20 / 9, -10 / 9, 20 / 9)
VARIANTS = [{"u": (1.0, 1.0, 1.0)}, {"v": (0.0, 2.0, 5.0)}, {"u": (-2.0, 1.0, 4.0), "v": (1.0, -3.0, 2.0)}]
TOL = 1e-9


def solve(u=(0.0, -4.0, 3.0), v=(-2.0, -1.0, 2.0)):
    return scale(dot(u, v) / dot(v, v), v)


def check(u=(0.0, -4.0, 3.0), v=(-2.0, -1.0, 2.0)):
    (k,), *_ = np.linalg.lstsq(np.array(v, ndmin=2).T, np.array(u), rcond=None)
    return tuple(float(k * c) for c in v)
