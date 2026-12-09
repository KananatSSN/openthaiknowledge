"""ข้อ 35 — เวกเตอร์ที่ขนานกับระนาบ P₁P₂P₃ (normal ⟨6, 10, 7⟩): ⟨10, 1, −10⟩ (option 2). ``solve`` takes dot products with the
cross-product normal; ``check`` writes the vector as a combination of two edges (least squares, zero residual).
"""

import numpy as np

from otk.sheets.sut72895_math._vec import cross, dot, sub

OPTIONS = {1: (5.0, 1.0, -5.0), 2: (10.0, 1.0, -10.0), 3: (-5.0, 1.0, 5.0), 4: (-10.0, 1.0, 10.0), 5: (5.0, 1.0, 5.0)}
PARAMS = {"p1": (5.0, 2.0, 0.0), "p2": (1.0, 3.0, 2.0), "p3": (3.0, -1.0, 6.0)}
ANSWER = (2,)
VARIANTS = [{"p1": (10.0, -3.0, 0.0)}, {"p3": (0.0, 0.0, 0.0)}, {"p1": (0.0, 0.0, 0.0), "p2": (5.0, 1.0, -5.0)}]


def solve(p1=(5.0, 2.0, 0.0), p2=(1.0, 3.0, 2.0), p3=(3.0, -1.0, 6.0)):
    n = cross(sub(p2, p1), sub(p3, p1))
    return tuple(k for k, w in OPTIONS.items() if abs(dot(n, w)) < 1e-12)


def check(p1=(5.0, 2.0, 0.0), p2=(1.0, 3.0, 2.0), p3=(3.0, -1.0, 6.0)):
    m = np.column_stack([np.subtract(p2, p1), np.subtract(p3, p1)])
    out = []
    for k, w in OPTIONS.items():
        coef, *_ = np.linalg.lstsq(m, np.array(w), rcond=None)
        if np.allclose(m @ coef, w, atol=1e-9):
            out.append(k)
    return tuple(out)
