"""ข้อ 1 — ∫₀¹ ∫₀^{arccos y} sec²(k sin x) dx dy, k = 1.

Reversing the order: 0 ≤ x ≤ π/2, 0 ≤ y ≤ cos x, so the integral is
∫₀^{π/2} cos x sec²(k sin x) dx = tan(k)/k, which is tan 1 for k = 1.

``check`` keeps the printed order, substituting y = cos t (dy = −sin t dt) so the
outer integrand stays smooth, and integrates with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 1.0}
ANSWER = math.tan(1.0)
VARIANTS = [{"k": 0.5}, {"k": 1.2}, {"k": 0.8}]
TOL = 1e-9


def solve(k=1.0):
    return math.tan(k) / k


def check(k=1.0):
    def inner(t):  # ∫₀^{arccos(cos t)} = ∫₀^t
        return gauss(lambda x: 1 / math.cos(k * math.sin(x)) ** 2, 0.0, t)

    return gauss(lambda t: math.sin(t) * inner(t), 0.0, math.pi / 2)
