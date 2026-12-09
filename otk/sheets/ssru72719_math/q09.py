"""ข้อ 1.9 — ∫₀^{2π}cos²(nx)dx = π for every whole n ≥ 1 (n = 1).

The answer is π. ``check`` integrates by Gauss quadrature, in pieces.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"n": 1}
ANSWER = math.pi
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 7}]
TOL = 1e-10


def solve(n=1):
    return math.pi


def check(n=1):
    return sum(gauss(lambda x: math.cos(n * x) ** 2, 2 * math.pi * i / 8, 2 * math.pi * (i + 1) / 8) for i in range(8))
