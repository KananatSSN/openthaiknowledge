"""ข้อ 20 — L⁻¹{(c s + d)/(s² + 2a s + b)} with complex roots (c = 1, d = 0, a = 2, b = 5).

f = e^{−ax}(c cos ωx + ((d − ca)/ω) sin ωx), ω = √(b − a²): e^{−2x}(cos x − 2 sin x). The answer
is (λ, ω, C, S) = (−2, 1, 1, −2). ``check`` uses residues.
"""

import math

from otk.sheets._shared.calculus import inverse_laplace_quadratic

PARAMS = {"c": 1.0, "d": 0.0, "a": 2.0, "b": 5.0}
ANSWER = (-2.0, 1.0, 1.0, -2.0)
VARIANTS = [{"d": 3.0}, {"b": 8.0}, {"a": -1.0, "c": 2.0}]


def solve(c=1.0, d=0.0, a=2.0, b=5.0):
    w = math.sqrt(b - a * a)
    return (-a, w, c, (d - c * a) / w)


def check(c=1.0, d=0.0, a=2.0, b=5.0):
    return inverse_laplace_quadratic(c, d, 2 * a, b)
