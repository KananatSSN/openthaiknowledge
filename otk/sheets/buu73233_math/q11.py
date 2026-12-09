"""ข้อ 11 — r(t) = eᵗ i + e^{−kt} j + t k (k = 2): r′(0) = ⟨1, −k, 1⟩, speed √(2 + k²) = √6.

The answer is √6. ``check`` differences r numerically at t = 0.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 2.0}
ANSWER = math.sqrt(6)
VARIANTS = [{"k": 1.0}, {"k": 0.0}, {"k": 3.0}]
TOL = 1e-8


def solve(k=2.0):
    return math.sqrt(2 + k * k)


def check(k=2.0):
    v = [deriv(f, 0.0) for f in (math.exp, lambda t: math.exp(-k * t), lambda t: t)]
    return math.hypot(*v)
