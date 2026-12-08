"""ข้อ 1 — ∫₀^{2√c} ∫_{y/2}^{√c} sin(x²) dx dy, c = π/2.

Reversing the order (0 ≤ x ≤ √c, 0 ≤ y ≤ 2x) gives ∫₀^{√c} 2x sin(x²) dx = 1 − cos c,
which is 1 for c = π/2.

``check`` keeps the printed order (inner x from y/2 to √c) with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"c": math.pi / 2}
ANSWER = 1.0
VARIANTS = [{"c": 1.0}, {"c": math.pi / 3}, {"c": 2.0}]


def solve(c=math.pi / 2):
    return 1 - math.cos(c)


def check(c=math.pi / 2):
    r = math.sqrt(c)
    return gauss2(lambda y, x: math.sin(x * x), 0.0, 2 * r, lambda y: y / 2, lambda y: r)
