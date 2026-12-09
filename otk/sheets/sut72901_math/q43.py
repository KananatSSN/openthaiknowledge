"""ข้อ 43 — เส้นตรงที่ขนานกับระนาบ 4x + y + 2z = 8: direction • n = 0, only L₁ (⟨−1, 2, 1⟩; option 1).

``solve`` takes dot products; ``check`` writes each direction in the plane's basis (least squares, zero residual).
"""

import numpy as np

from ._plane_lines import DIRECTIONS

PARAMS = {"n": (4.0, 1.0, 2.0)}
ANSWER = (1,)
VARIANTS = [{"n": (1.0, 0.0, -2.0)}, {"n": (1.0, -1.0, 0.0)}, {"n": (0.0, 1.0, -2.0)}]


def solve(n=(4.0, 1.0, 2.0)):
    return tuple(k for k, d in DIRECTIONS.items() if sum(a * b for a, b in zip(n, d)) == 0)


def check(n=(4.0, 1.0, 2.0)):
    span = np.linalg.svd(np.array([n]))[2][1:].T
    out = []
    for k, d in DIRECTIONS.items():
        coef, *_ = np.linalg.lstsq(span, np.array(d), rcond=None)
        if np.allclose(span @ coef, d, atol=1e-9):
            out.append(k)
    return tuple(out)
