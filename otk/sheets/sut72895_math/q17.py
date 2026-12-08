"""ข้อ 17 — เวกเตอร์ตั้งฉากกับระนาบ P₁P₂P₃: ⟨−2, 1, −2⟩, ⟨50, −25, 50⟩ and ⟨4, −2, 4⟩ are all multiples of ⟨−10, 5, −10⟩:
option 4. ``solve`` tests parallelism with the cross product; ``check`` tests orthogonality to two edges with numpy.
"""

import numpy as np

from ._opts import with_all
from ._vec import cross, parallel, sub

OPTIONS = {1: (-2.0, 1.0, -2.0), 2: (50.0, -25.0, 50.0), 3: (4.0, -2.0, 4.0)}
PARAMS = {"p1": (2.0, 2.0, 0.0), "p2": (-1.0, 0.0, 2.0), "p3": (0.0, 4.0, 3.0)}
ANSWER = (1, 2, 3, 4)
VARIANTS = [{"p1": (1.0, 2.0, 1.0)}, {"p3": (2.0, 1.0, 0.0)}, {"p2": (0.0, 1.0, 1.0), "p3": (2.0, 2.0, 2.0)}]


def solve(p1=(2.0, 2.0, 0.0), p2=(-1.0, 0.0, 2.0), p3=(0.0, 4.0, 3.0)):
    n = cross(sub(p2, p1), sub(p3, p1))
    return with_all([k for k, m in OPTIONS.items() if parallel(n, m)])


def check(p1=(2.0, 2.0, 0.0), p2=(-1.0, 0.0, 2.0), p3=(0.0, 4.0, 3.0)):
    e1, e2 = np.subtract(p2, p1), np.subtract(p3, p1)
    return with_all([k for k, m in OPTIONS.items() if abs(np.dot(m, e1)) < 1e-9 and abs(np.dot(m, e2)) < 1e-9])
