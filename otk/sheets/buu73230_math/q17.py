"""ข้อ 17 — ∫(x² + b x)ln x dx (b = 4) = (x³/3 + b x²/2)ln x − x³/9 − b x²/4 + C = (x³/3 + 2x²)ln x − x³/9 − x² + C;
basis (x³ln x, x²ln x, x³, x²).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.5, 2.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 4.0}
ANSWER = (1 / 3, 2.0, -1 / 9, -1.0)
VARIANTS = [{"b": 0.0}, {"b": -2.0}, {"b": 1.0}]
TOL = 1e-7
NOTE = "The transcriber's worked answer ends in −2x; ∫2x dx = x², so the antiderivative ends in −x²."


def solve(b=4.0):
    return (1 / 3, b / 2, -1 / 9, -b / 4)


def check(b=4.0):
    basis = [lambda x: x ** 3 * math.log(x), lambda x: x * x * math.log(x), lambda x: x ** 3, lambda x: x * x]
    return fit(lambda x: (x * x + b * x) * math.log(x), basis, 1.0, sample(0.5, 2.5, 16))
