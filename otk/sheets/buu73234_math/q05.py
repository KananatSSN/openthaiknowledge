"""ข้อ 5 — หมุน x = 2y + 1 (1 ≤ x ≤ 3, so 0 ≤ y ≤ 1) รอบแกน y: S = 2π∫₀¹(2y + 1)√5 dy = 4π√5.

The answer is 4π√5. ``check`` sums the lateral areas of conical frusta over a fine partition (π(r₁ + r₂)·slant).
"""

import math

PARAMS = {"m": 2.0}
ANSWER = 4 * math.pi * math.sqrt(5)
VARIANTS = [{"m": 1.0}, {"m": 3.0}, {"m": 0.5}]
TOL = 1e-9


def solve(m=2.0):
    y1 = 2 / m                                     # x runs from 1 to 3
    return 2 * math.pi * math.sqrt(1 + m * m) * (m * y1 * y1 / 2 + y1)


def check(m=2.0):
    y1 = 2 / m
    ys = [y1 * i / 1000 for i in range(1001)]
    return sum(math.pi * ((m * a + 1) + (m * b + 1)) * math.hypot(b - a, m * (b - a)) for a, b in zip(ys, ys[1:]))
