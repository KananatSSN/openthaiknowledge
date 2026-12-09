"""ข้อ 7 — lim_{t→2} r(t), r = ⟨ln(t − 1)/(t − 2), e^{t−2}/(2 − t²), cos(tπ/2)/(t³ − k)⟩ (k = 2): ⟨1, −1/2, −1/(8 − k)⟩ = ⟨1, −1/2, −1/6⟩.

The answer is the limit vector. ``check`` evaluates each component around t = 2 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 2.0}
ANSWER = (1.0, -0.5, -1 / 6)
VARIANTS = [{"k": 0.0}, {"k": 4.0}, {"k": -1.0}]
TOL = 1e-8


def solve(k=2.0):
    return (1.0, -0.5, -1 / (8 - k))


def check(k=2.0):
    return (near(lambda t: math.log(t - 1) / (t - 2), 2.0),
            near(lambda t: math.exp(t - 2) / (2 - t * t), 2.0),
            near(lambda t: math.cos(t * math.pi / 2) / (t ** 3 - k), 2.0))
