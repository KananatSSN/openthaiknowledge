"""ข้อ 9 — พื้นที่ภายในทั้ง r = 3cos θ และ r = 1 + cos θ: they meet at cos θ = 1/2 (θ = ±π/3);
∫₀^{π/3}(1 + cos θ)²dθ + ∫_{π/3}^{π/2}9cos²θ dθ = (π/2 + 9√3/8) + (3π/4 − 9√3/8) = 5π/4.

The paper asks for the integral only; the answer records its value 5π/4. ``solve`` uses the antiderivatives; ``check`` finds
the crossing by bisection and integrates ½min(r₁, r₂)² over θ ∈ [−π/2, π/2] by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 3.0}
ANSWER = 5 * math.pi / 4
VARIANTS = [{"a": 2.0}, {"a": 4.0}, {"a": 6.0}]
TOL = 1e-9
NOTE = "The paper asks for the integral only; the recorded answer is its value."


def solve(a=3.0):
    t = math.acos(1 / (a - 1))                     # a cos θ = 1 + cos θ
    card = t + 2 * math.sin(t) + t / 2 + math.sin(2 * t) / 4                   # ∫₀ᵗ(1 + cos θ)²
    circ = a * a * ((math.pi / 4) - (t / 2 + math.sin(2 * t) / 4))            # ∫_t^{π/2} a²cos²θ
    return card + circ


def check(a=3.0):
    lo, hi = 0.0, math.pi / 2
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if a * math.cos(mid) > 1 + math.cos(mid) else (lo, mid)
    t = (lo + hi) / 2

    def half_r2(th):
        return 0.5 * min(a * math.cos(th), 1 + math.cos(th)) ** 2

    return 2 * (gauss(half_r2, 0.0, t) + gauss(half_r2, t, math.pi / 2))
