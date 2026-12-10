"""ข้อ 7 (digest 20) — ∫₀^{π/2}sin^m x cos^n x dx (m, n) = (3, 5): (1/2)B((m + 1)/2, (n + 1)/2) = (1/2)·Γ(2)Γ(3)/Γ(5) = 1/24.

The answer is the integral. ``check`` integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"m": 3, "n": 5}
ANSWER = 1 / 24
VARIANTS = [{"m": 1}, {"n": 2}, {"m": 4, "n": 4}]
TOL = 1e-10


def solve(m=3, n=5):
    a, b = (m + 1) / 2, (n + 1) / 2
    return 0.5 * math.exp(math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b))


def check(m=3, n=5):
    return gauss(lambda x: math.sin(x) ** m * math.cos(x) ** n, 0.0, math.pi / 2)
