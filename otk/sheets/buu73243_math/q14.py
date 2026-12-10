"""ข้อ 14 — f = 0 on (−π, 0), cx on (0, π) (c = π), period 2π: bₙ = (1/π)∫₀^π cx sin nx dx = (c/π)·π(−1)^{n+1}/n = π(−1)^{n+1}/n.

The answer is b₁, …, b₄. ``check`` integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": math.pi}
NS = (1, 2, 3, 4)
VARIANTS = [{"c": 1.0}, {"c": -2.0}, {"c": 0.5}]
TOL = 1e-10


def solve(c=math.pi):
    return tuple(c * (-1) ** (n + 1) / n for n in NS)


def check(c=math.pi):
    return tuple(gauss(lambda x: c * x * math.sin(n * x), 0.0, math.pi) / math.pi for n in NS)


ANSWER = solve()
