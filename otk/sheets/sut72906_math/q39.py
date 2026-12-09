"""ข้อ 39 — ความเร่งของ r(t) ที่ t₀ = π/4: r″ = ⟨sec t tan²t + sec³t, 2csc²t cot t, 2sec²t tan t⟩ = ⟨3√2, 4, 4⟩.
``check``: second differences.
"""

import math

from ._r38 import acceleration, r

PARAMS = {"t0": math.pi / 4}
ANSWER = (3 * math.sqrt(2), 4.0, 4.0)
VARIANTS = [{"t0": math.pi / 6}, {"t0": 1.0}, {"t0": 0.5}]
TOL = 1e-5


def solve(t0=math.pi / 4):
    return acceleration(t0)


def check(t0=math.pi / 4):
    h = 1e-4
    return tuple((a - 2 * b + c) / (h * h) for a, b, c in zip(r(t0 + h), r(t0), r(t0 - h)))
