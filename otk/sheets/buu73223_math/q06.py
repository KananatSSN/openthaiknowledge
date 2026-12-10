"""ข้อ 6 — ∫((x³ + √x)/x² + 4ˣ − π/x + sec²x + 10)dx = x²/2 − 2/√x + 4ˣ/ln 4 − π ln|x| + tan x + 10x + C.

The answer is the coefficients on (x², x^{−1/2}, bˣ, ln x, tan x, x): (1/2, −2, 1/ln 4, −π, 1, 10). ``check`` fits quadrature
values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 4.0, "m": math.pi, "c": 10.0}
ANSWER = (0.5, -2.0, 1 / math.log(4), -math.pi, 1.0, 10.0)
VARIANTS = [{"b": 2.0}, {"m": 1.0}, {"c": -3.0, "b": 3.0}]
TOL = 1e-7


def solve(b=4.0, m=math.pi, c=10.0):
    return (0.5, -2.0, 1 / math.log(b), -m, 1.0, c)


def check(b=4.0, m=math.pi, c=10.0):
    def integrand(x):
        return (x ** 3 + math.sqrt(x)) / x ** 2 + b ** x - m / x + 1 / math.cos(x) ** 2 + c

    basis = [lambda x: x * x, lambda x: x ** -0.5, lambda x: b ** x, math.log, math.tan, lambda x: x]
    return fit(integrand, basis, 0.5, sample(0.6, 1.3, 14))
