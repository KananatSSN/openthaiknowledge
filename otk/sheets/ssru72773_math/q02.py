"""ข้อ 2 — f(x) = xᵖ sin(1/x), f(0) = 0 (p = 2): (f(h) − f(0))/h = h^(p−1) sin(1/h) → 0 for p > 1, so f′(0) = 0; for p = 1 it oscillates.

The answer is (verdict, f′(0)). ``solve`` decides by p; ``check`` samples the difference quotient for h between 10⁻¹² and 10⁻¹⁰ on
both sides.
"""

import math

PARAMS = {"p": 2.0}
ANSWER = ("differentiable", 0.0)
VARIANTS = [{"p": 3.0}, {"p": 1.0}, {"p": 1.5}]
TOL = 1e-9


def solve(p=2.0):
    return ("differentiable", 0.0) if p > 1 else ("not differentiable", None)


def check(p=2.0):
    hs = [s * 10.0 ** -k * (1 + j / 7) for k in (10, 11, 12) for j in range(7) for s in (1, -1)]
    q = [abs(h) ** p * math.sin(1 / h) / h for h in hs]
    return ("differentiable", 0.0) if max(abs(v) for v in q) < 1e-3 else ("not differentiable", None)
