"""ข้อ 30 — เวกเตอร์ตั้งฉากกับ L₁ (⟨1, 1, −2⟩) และ L₂ (⟨1, −1, −2⟩): d₁ × d₂ = ⟨−4, 0, −2⟩ ∥ ⟨2, 0, 1⟩ (option 4).

``solve`` tests parallelism with the cross product; ``check`` tests zero dot products with numpy.
"""

import numpy as np

from otk.sheets.sut72895_math._vec import cross, parallel

OPTIONS = {1: (0.0, 1.0, 2.0), 2: (0.0, 2.0, 1.0), 3: (2.0, 1.0, 0.0), 4: (2.0, 0.0, 1.0), 5: (1.0, 2.0, 0.0)}
PARAMS = {"d1": (1.0, 1.0, -2.0), "d2": (1.0, -1.0, -2.0)}
ANSWER = (4,)
VARIANTS = [{"d1": (2.0, -1.0, 0.0), "d2": (0.0, 2.0, -1.0)}, {"d2": (1.0, 2.0, 0.0)}, {"d1": (0.0, 1.0, 0.0), "d2": (1.0, 0.0, -2.0)}]


def solve(d1=(1.0, 1.0, -2.0), d2=(1.0, -1.0, -2.0)):
    n = cross(d1, d2)
    return tuple(k for k, w in OPTIONS.items() if parallel(n, w))


def check(d1=(1.0, 1.0, -2.0), d2=(1.0, -1.0, -2.0)):
    return tuple(k for k, w in OPTIONS.items() if abs(np.dot(w, d1)) < 1e-12 and abs(np.dot(w, d2)) < 1e-12)
