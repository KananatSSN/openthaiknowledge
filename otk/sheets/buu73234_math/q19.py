"""ข้อ 19 — ∫_a^{a+w} dx/(x − a) (a = 5, w = 2) = lim_{ε→0⁺}(ln w − ln ε) = ∞: ลู่ออก.

The answer is "inf". ``check`` integrates from a + ε for ε = 10⁻⁴, 10⁻⁸ and sees the value grow by ln 10⁴ (it would settle if
the integral converged).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 5.0, "w": 2.0}
ANSWER = "inf"
VARIANTS = [{"a": 0.0}, {"w": 10.0}, {"a": -3.0, "w": 0.5}]


def solve(a=5.0, w=2.0):
    return "inf"


def check(a=5.0, w=2.0):
    def tail(eps):
        # split [a + ε, a + w] geometrically so each Gauss piece is smooth
        edges = [a + eps * (w / eps) ** (i / 40) for i in range(41)]
        return sum(gauss(lambda x: 1 / (x - a), lo, hi) for lo, hi in zip(edges, edges[1:]))

    grow = tail(1e-8) - tail(1e-4)
    return "inf" if abs(grow - math.log(1e4)) < 1e-6 else None
