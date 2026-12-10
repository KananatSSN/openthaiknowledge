"""ข้อ 5 — การแปลงลาปลาซผกผันของ (c s + d)/(s² + 2a s + b) (c = 1, d = 2, a = 3, b = 11).

Completing the square, (s + a)² + ω² with ω = √(b − a²), gives
f(t) = e^{−at}(c cos ωt + ((d − ca)/ω) sin ωt). The answer is (λ, ω, C, S) for
f = e^{λt}(C cos ωt + S sin ωt): (−3, √2, 1, −1/√2), i.e. e^{−3t}(cos √2 t − sin √2 t/√2).

``check`` takes the residues of F(s)e^{st} at the complex roots of the denominator.
"""

import math

from otk.sheets._shared.calculus import inverse_laplace_quadratic

PARAMS = {"c": 1.0, "d": 2.0, "a": 3.0, "b": 11.0}
ANSWER = (-3.0, math.sqrt(2), 1.0, -1 / math.sqrt(2))
VARIANTS = [{"c": 2.0, "d": 0.0, "a": -2.0, "b": 8.0}, {"a": 1.0, "b": 5.0}, {"c": 0.0, "d": 3.0, "a": 0.0, "b": 9.0}]


def solve(c=1.0, d=2.0, a=3.0, b=11.0):
    w = math.sqrt(b - a * a)
    return (-a, w, c, (d - c * a) / w)


def check(c=1.0, d=2.0, a=3.0, b=11.0):
    return inverse_laplace_quadratic(c, d, 2 * a, b)
