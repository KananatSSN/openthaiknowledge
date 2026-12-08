"""ข้อ 19 — L⁻¹{1/(s² + 2a s + b)} (2a = −4, b = 5) = e^{2x} sin x.

Complex roots −a ± iω, ω = √(b − a²): f = e^{−ax} sin(ωx)/ω. The answer is (λ, ω, C, S)
for e^{λx}(C cos ωx + S sin ωx): (2, 1, 0, 1). ``check`` uses residues.
"""

import math

from otk.sheets._shared.calculus import inverse_laplace_quadratic

PARAMS = {"two_a": -4.0, "b": 5.0}
ANSWER = (2.0, 1.0, 0.0, 1.0)
VARIANTS = [{"b": 8.0}, {"two_a": 2.0}, {"two_a": 0.0, "b": 9.0}]


def solve(two_a=-4.0, b=5.0):
    a = two_a / 2
    w = math.sqrt(b - a * a)
    return (-a, w, 0.0, 1 / w)


def check(two_a=-4.0, b=5.0):
    return inverse_laplace_quadratic(0.0, 1.0, two_a, b)
