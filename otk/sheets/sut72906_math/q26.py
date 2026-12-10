"""ข้อ 26 — เวกเตอร์ตั้งฉากกับ L₁ (⟨3, −1, −2⟩) และ L₂ (⟨2, −3, 1⟩): d₁ × d₂ = ⟨−7, −7, −7⟩ ∥ ⟨5, 5, 5⟩ (option 5)
(the family of sut72901 q30, with this item's options).
"""

import numpy as np

from otk.sheets.sut72895_math._vec import cross, parallel

OPTIONS = {1: (-1.0, 1.0, 1.0), 2: (2.0, -2.0, 2.0), 3: (-3.0, -3.0, 3.0), 4: (4.0, 4.0, -4.0), 5: (5.0, 5.0, 5.0)}
PARAMS = {"d1": (3.0, -1.0, -2.0), "d2": (2.0, -3.0, 1.0)}
ANSWER = (5,)
VARIANTS = [{"d1": (1.0, 1.0, 0.0), "d2": (0.0, 1.0, 1.0)}, {"d2": (1.0, 0.0, 1.0)}, {"d1": (1.0, -1.0, 0.0), "d2": (0.0, 1.0, 1.0)}]


def solve(d1=(3.0, -1.0, -2.0), d2=(2.0, -3.0, 1.0)):
    n = cross(d1, d2)
    return tuple(k for k, w in OPTIONS.items() if parallel(n, w))


def check(d1=(3.0, -1.0, -2.0), d2=(2.0, -3.0, 1.0)):
    return tuple(k for k, w in OPTIONS.items() if abs(np.dot(w, d1)) < 1e-12 and abs(np.dot(w, d2)) < 1e-12)
