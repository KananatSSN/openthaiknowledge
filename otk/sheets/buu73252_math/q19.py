"""ข้อ 19 — y⁽⁴⁾ − 3y‴ + 6y″ = 0: r²(r² − 3r + 6) = 0, roots 0, 0, (3 ± i√15)/2:
y = c₁ + c₂x + e^{3x/2}(c₃cos(√15x/2) + c₄sin(√15x/2)). The answer is the basis (``_char``).
"""

import math

from ._char import basis, basis_numeric

PARAMS = {"coeffs": (1.0, -3.0, 6.0, 0.0, 0.0)}
ANSWER = ((0, 0.0, 0.0, "exp"), (0, 1.5, math.sqrt(15) / 2, "cos"), (0, 1.5, math.sqrt(15) / 2, "sin"), (1, 0.0, 0.0, "exp"))
VARIANTS = [{"coeffs": (1.0, -2.0, 5.0, 0.0, 0.0)}, {"coeffs": (1.0, 0.0, 4.0, 0.0)}, {"coeffs": (1.0, -5.0, 6.0, 0.0, 0.0, 0.0)}]
TOL = 1e-6


def solve(coeffs=(1.0, -3.0, 6.0, 0.0, 0.0)):
    return basis(coeffs)


def check(coeffs=(1.0, -3.0, 6.0, 0.0, 0.0)):
    return basis_numeric(coeffs)
