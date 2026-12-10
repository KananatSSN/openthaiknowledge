"""ข้อ 7 — ∫(8x³ + 5)/(4x² − 10x + 25)dx: since 8x³ + 125 = (2x + 5)(4x² − 10x + 25), the integrand is 2x + 5 − 120/(4x² − 10x + 25),
and ∫dx/(4x² − 10x + 25) = (1/(5√3)) arctan((4x − 5)/(5√3)): x² + 5x − 8√3 arctan(√3(4x − 5)/15) + C.

The answer is the coefficients on (x², x, arctan((4x − 5)/(5√3))): (1, 5, −8√3). ``check`` fits quadrature values
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 5.0}
ANSWER = (1.0, 5.0, -8 * math.sqrt(3))
VARIANTS = [{"c": 125.0}, {"c": 0.0}, {"c": -3.0}]
TOL = 1e-7


def solve(c=5.0):
    """Numerator 8x³ + c: the remainder is c − 125, so the arctan coefficient is (c − 125)/(5√3)."""
    return (1.0, 5.0, (c - 125) / (5 * math.sqrt(3)))


def check(c=5.0):
    basis = [lambda x: x * x, lambda x: x, lambda x: math.atan((4 * x - 5) / (5 * math.sqrt(3)))]
    return fit(lambda x: (8 * x ** 3 + c) / (4 * x * x - 10 * x + 25), basis, 0.0, sample(-2.0, 4.0, 16))
