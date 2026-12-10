"""ข้อ 4 — y = (2/3)(x² − 1)^{3/2}, 1 ≤ x ≤ b (b = 3): y′ = 2x√(x² − 1), 1 + y′² = 4x⁴ − 4x² + 1 = (2x² − 1)², so
L = ∫₁ᵇ(2x² − 1)dx = 46/3.

The paper asks for the integral only; the answer records its value 46/3. ``check`` sums chord lengths of the curve.
"""

import math

PARAMS = {"b": 3.0}
ANSWER = 46 / 3
VARIANTS = [{"b": 2.0}, {"b": 1.5}, {"b": 5.0}]
TOL = 1e-7
NOTE = ("The transcriber's integrand √(x⁴ − x² + 1) is wrong: 1 + y′² = (2x² − 1)², so the length is ∫₁³(2x² − 1)dx = 46/3. "
        "The paper asks for the integral only.")


def solve(b=3.0):
    return (2 * b ** 3 / 3 - b) - (2 / 3 - 1)


def check(b=3.0):
    n = 200000
    xs = [1 + (b - 1) * i / n for i in range(n + 1)]
    pts = [(x, 2 / 3 * (x * x - 1) ** 1.5) for x in xs]
    return sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
