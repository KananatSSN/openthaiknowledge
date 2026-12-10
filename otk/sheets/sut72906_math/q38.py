"""ข้อ 38 — อัตราเร็วของ r(t) = sec t i + cot t j + tan t k ที่ t₀ = π/4: r′ = ⟨√2, −2, 2⟩, |r′| = √10. ``check``: central differences."""

import math

from ._r38 import r, velocity

PARAMS = {"t0": math.pi / 4}
ANSWER = math.sqrt(10)
VARIANTS = [{"t0": math.pi / 6}, {"t0": 1.0}, {"t0": 0.5}]
TOL = 1e-7


def solve(t0=math.pi / 4):
    return math.sqrt(sum(v * v for v in velocity(t0)))


def check(t0=math.pi / 4):
    h = 1e-5
    return math.sqrt(sum(((a - b) / (2 * h)) ** 2 for a, b in zip(r(t0 + h), r(t0 - h))))
