"""ข้อ 27 — L{e^{−ax} sin(bx) − c x} (a = 1, b = 2, c = 1).

b/(s² + 2as + a² + b²) − c/s² = ((b − c)s² − 2ac s − c(a² + b²))/(s²(s² + 2as + a² + b²))
= (s² − 2s − 5)/(s⁴ + 2s³ + 5s²). The answer is ((b − c, −2ac, −c(a² + b²)), (1, 2a, a² + b², 0, 0)).
``check`` fits numeric transforms.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"a": 1.0, "b": 2.0, "c": 1.0}
ANSWER = ((1.0, -2.0, -5.0), (1.0, 2.0, 5.0, 0.0, 0.0))
VARIANTS = [{"a": 2.0}, {"b": 1.0}, {"c": 3.0}]
TOL = 1e-5


def solve(a=1.0, b=2.0, c=1.0):
    return ((b - c, -2 * a * c, -c * (a * a + b * b)), (1.0, 2 * a, a * a + b * b, 0.0, 0.0))


def check(a=1.0, b=2.0, c=1.0):
    values = [(s, laplace(lambda t: math.exp(-a * t) * math.sin(b * t) - c * t, s, cut=(4.0, 15.0, 60.0)))
              for s in (1.0 + 0.5 * j for j in range(8))]
    return rational_fit(values, 2, 4)
