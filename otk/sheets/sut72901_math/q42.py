"""ข้อ 42 — เส้นตรงที่ตั้งฉากกับระนาบ 4x + y + 2z = 8: direction parallel to the normal ⟨4, 1, 2⟩, only L₄ (option 4).

``solve`` tests a zero cross product; ``check`` tests that the direction is orthogonal to two vectors spanning the plane.
"""

import numpy as np

from otk.sheets.sut72895_math._vec import parallel

from ._plane_lines import DIRECTIONS

PARAMS = {"n": (4.0, 1.0, 2.0)}
ANSWER = (4,)
VARIANTS = [{"n": (-1.0, 2.0, 1.0)}, {"n": (1.0, 1.0, 1.0)}, {"n": (2.0, 0.0, 1.0)}]


def solve(n=(4.0, 1.0, 2.0)):
    return tuple(k for k, d in DIRECTIONS.items() if parallel(n, d))


def check(n=(4.0, 1.0, 2.0)):
    span = np.linalg.svd(np.array([n]))[2][1:]
    return tuple(k for k, d in DIRECTIONS.items() if all(abs(np.dot(w, d)) < 1e-9 for w in span))
