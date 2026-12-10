"""ข้อ 32 — เวกเตอร์ที่ไม่ขนานกับระนาบ P₁P₂P₃ (normal ⟨4, −8, 6⟩): ⟨4, 2, 1⟩ has dot product 6 (option 4); the others are 0.

``solve`` takes dot products with the cross-product normal; ``check`` tries to write each vector as a combination of two
edges (least squares) and keeps those it cannot.
"""

import numpy as np

from otk.sheets.sut72895_math._vec import cross, dot, sub

OPTIONS = {1: (-1.0, 1.0, 2.0), 2: (3.0, 0.0, -2.0), 3: (3.0, 3.0, 2.0), 4: (4.0, 2.0, 1.0), 5: (5.0, 1.0, -2.0)}
PARAMS = {"p1": (2.0, 4.0, 3.0), "p2": (4.0, 5.0, 3.0), "p3": (-2.0, 5.0, 7.0)}
ANSWER = (4,)
VARIANTS = [{"p3": (0.0, 0.0, 0.0)}, {"p1": (0.0, 0.0, 0.0), "p2": (4.0, 2.0, 1.0)}, {"p1": (2.0, 4.0, 0.0)}]


def solve(p1=(2.0, 4.0, 3.0), p2=(4.0, 5.0, 3.0), p3=(-2.0, 5.0, 7.0)):
    n = cross(sub(p2, p1), sub(p3, p1))
    return tuple(k for k, w in OPTIONS.items() if abs(dot(n, w)) > 1e-12)


def check(p1=(2.0, 4.0, 3.0), p2=(4.0, 5.0, 3.0), p3=(-2.0, 5.0, 7.0)):
    m = np.column_stack([np.subtract(p2, p1), np.subtract(p3, p1)])
    out = []
    for k, w in OPTIONS.items():
        coef, *_ = np.linalg.lstsq(m, np.array(w), rcond=None)
        if not np.allclose(m @ coef, w, atol=1e-9):
            out.append(k)
    return tuple(out)
