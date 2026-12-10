"""ข้อ 30 — ความเร็วของ r(t) = sec t i + tan t j + (4t/3) k ที่ t₀ = π/4: r′ = ⟨sec t tan t, sec²t, 4/3⟩ = ⟨√2, 2, 4/3⟩.

``check`` differentiates each component numerically.
"""

import math

PARAMS = {"t0": math.pi / 4}
ANSWER = (math.sqrt(2), 2.0, 4 / 3)
VARIANTS = [{"t0": math.pi / 6}, {"t0": 0.0}, {"t0": 1.0}]
TOL = 1e-7


def _r(t):
    return (1 / math.cos(t), math.tan(t), 4 * t / 3)


def solve(t0=math.pi / 4):
    s, tn = 1 / math.cos(t0), math.tan(t0)
    return (s * tn, s * s, 4 / 3)


def check(t0=math.pi / 4):
    h = 1e-5
    return tuple((a - b) / (2 * h) for a, b in zip(_r(t0 + h), _r(t0 - h)))
