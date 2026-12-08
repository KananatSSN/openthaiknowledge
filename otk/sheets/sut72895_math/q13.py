"""ข้อ 13 — เวกเตอร์ที่ขนานกับ u × v = ⟨2, −4, −6⟩ (u = ⟨1, 2, −1⟩, v = ⟨3, 0, 1⟩): ⟨1, −2, −3⟩ (option 1).

The answer is the tuple of parallel options. ``solve`` tests a zero cross product with u × v; ``check`` tests with
numpy that the option is orthogonal to both u and v.
"""

import numpy as np

from ._vec import cross, parallel

OPTIONS = {1: (1.0, -2.0, -3.0), 2: (1.0, 2.0, -3.0), 3: (-1.0, 3.0, -2.0), 4: (-1.0, -2.0, -3.0), 5: (-1.0, -3.0, 2.0)}
PARAMS = {"u": (1.0, 2.0, -1.0), "v": (3.0, 0.0, 1.0)}
ANSWER = (1,)
VARIANTS = [{"v": (1.0, 0.0, 1.0)}, {"u": (2.0, 1.0, -1.0), "v": (1.0, 2.0, 1.0)}, {"u": (0.0, 3.0, 1.0)}]


def solve(u=(1.0, 2.0, -1.0), v=(3.0, 0.0, 1.0)):
    n = cross(u, v)
    return tuple(k for k, w in OPTIONS.items() if parallel(n, w))


def check(u=(1.0, 2.0, -1.0), v=(3.0, 0.0, 1.0)):
    return tuple(k for k, w in OPTIONS.items() if abs(np.dot(w, u)) < 1e-12 and abs(np.dot(w, v)) < 1e-12)
