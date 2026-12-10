"""ข้อ 40 — ∫₀^{2π}∫₀^{π/2}∫₀^R ρ⁵ cos²φ sin φ dρ dφ dθ (R = 2) = 2π·(R⁶/6)·(1/3) = πR⁶/9 = 64π/9.

``check`` integrates all three layers with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss3

PARAMS = {"R": 2.0}
ANSWER = 64 * math.pi / 9
VARIANTS = [{"R": 1.0}, {"R": 3.0}, {"R": 1.5}]


def solve(R=2.0):
    return math.pi * R ** 6 / 9


def check(R=2.0):
    return gauss3(lambda t, p, r: r ** 5 * math.cos(p) ** 2 * math.sin(p), 0.0, 2 * math.pi,
                  lambda t: 0.0, lambda t: math.pi / 2, lambda t, p: 0.0, lambda t, p: R, n=16)
