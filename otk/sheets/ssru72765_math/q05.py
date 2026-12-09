"""ข้อ 4.2 — f(x) = x + c ln x (c = 1): injective and continuous with f′ = 1 + c/x ≠ 0, so by the Inverse Function Theorem f⁻¹ is
differentiable (on f(R⁺) = R) with (f⁻¹)′(y) = 1/f′(f⁻¹(y)).

An explanation item; the answer records the verdict. ``check`` tests f′ > 0 on a grid over (0, 1000].
"""


PARAMS = {"c": 1.0}
ANSWER = "differentiable"
VARIANTS = [{"c": 0.0}, {"c": 3.0}, {"c": -2.0}]
NOTE = "An explanation item; recorded as the verdict (the paper says 'on R⁺'; f⁻¹ is defined on f(R⁺), which is R for c > 0)."


def solve(c=1.0):
    return "differentiable" if c >= 0 else "not invertible"


def check(c=1.0):
    dpos = all(1 + c / (x / 100) > 0 for x in range(1, 100001))
    return "differentiable" if dpos else "not invertible"
