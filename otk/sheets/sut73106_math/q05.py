"""ข้อ 5 — การแปลงลาปลาซผกผันของ F(s) = (c s + d)/(s² + 2a s + b) (c = 2, d = 0, a = −2, b = 8).

With ω = √(b − a²): f(t) = e^{−at}(c cos ωt + ((d − ca)/ω) sin ωt). The answer is (λ, ω, C, S)
for f = e^{λt}(C cos ωt + S sin ωt): (2, 2, 2, 2), i.e. 2e^{2t}(cos 2t + sin 2t).

``check`` takes the residues of F(s)e^{st} at the complex roots.
"""

import math

from otk.sheets._shared.calculus import inverse_laplace_quadratic

PARAMS = {"c": 2.0, "d": 0.0, "a": -2.0, "b": 8.0}
ANSWER = (2.0, 2.0, 2.0, 2.0)
VARIANTS = [{"c": 1.0, "d": 2.0, "a": 3.0, "b": 11.0}, {"d": 4.0}, {"a": -1.0, "b": 2.0}]


def solve(c=2.0, d=0.0, a=-2.0, b=8.0):
    w = math.sqrt(b - a * a)
    return (-a, w, c, (d - c * a) / w)


def check(c=2.0, d=0.0, a=-2.0, b=8.0):
    return inverse_laplace_quadratic(c, d, 2 * a, b)
