"""ข้อ 31 — อัตราเร็วที่ t₀ = π/6: |⟨sec t tan t, sec²t, 4/3⟩| = √(4/9 + 16/9 + 16/9) = 2. ข้อ 30's velocity, by its length."""

import math

from . import q30

PARAMS = {"t0": math.pi / 6}
ANSWER = 2.0
VARIANTS = [{"t0": math.pi / 4}, {"t0": 0.0}, {"t0": 1.0}]
TOL = 1e-7


def solve(t0=math.pi / 6):
    return math.sqrt(sum(v * v for v in q30.solve(t0)))


def check(t0=math.pi / 6):
    return math.sqrt(sum(v * v for v in q30.check(t0)))
