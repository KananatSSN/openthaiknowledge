"""ข้อ 4.2 — f(x) = x + ceˣ (c = 1): injective, continuous, onto R and f′ > 0, so by the Inverse Function Theorem f⁻¹ is differentiable on R.

An explanation item; the answer records the verdict. ``check`` tests f′ > 0 on a grid and that f(±700) spans [−500, 500].
"""

import math

PARAMS = {"c": 1.0}
ANSWER = "differentiable on R"
VARIANTS = [{"c": 0.0}, {"c": 3.0}, {"c": -1.0}]
NOTE = "An explanation item; recorded as the verdict (the printed solution argues that f⁻¹ is differentiable)."


def solve(c=1.0):
    return "differentiable on R" if c >= 0 else "not invertible on R"


def check(c=1.0):
    def f(x):
        return x + c * math.exp(x)

    dpos = all(1 + c * math.exp(x / 100) > 0 for x in range(-70000, 70001, 7))
    return "differentiable on R" if dpos and f(-700) < -500 and f(700) > 500 else "not invertible on R"
