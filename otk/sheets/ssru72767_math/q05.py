"""ข้อ 4.2 — f(x) = eˣ − ce⁻ˣ (c = 1): injective, continuous, onto R and f′ > 0, so by the Inverse Function Theorem f⁻¹ is differentiable on
R (for c = 0, f = eˣ and f⁻¹ = ln lives on (0, ∞)).

An explanation item; the answer records the verdict. ``check`` tests f′ > 0 on a grid and where f(±700) lie.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = "differentiable on R"
VARIANTS = [{"c": 0.0}, {"c": 3.0}, {"c": -1.0}]
NOTE = "An explanation item; recorded as the verdict."


def solve(c=1.0):
    if c < 0:
        return "not invertible"
    return "differentiable on R" if c > 0 else "differentiable on (0, inf)"


def check(c=1.0):
    if not all(math.exp(x / 100) + c * math.exp(-x / 100) > 0 for x in range(-70000, 70001, 7)):
        return "not invertible"
    low = math.exp(-700) - c * math.exp(700)
    return "differentiable on R" if low < -500 else "differentiable on (0, inf)"
