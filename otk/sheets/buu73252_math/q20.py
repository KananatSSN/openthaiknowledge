"""ข้อ 20 — y⁽⁴⁾ − y = 0: r⁴ − 1 = (r² − 1)(r² + 1), roots ±1, ±i: y = c₁eˣ + c₂e^{−x} + c₃cos x + c₄sin x (``_char``)."""

from ._char import basis, basis_numeric

PARAMS = {"coeffs": (1.0, 0.0, 0.0, 0.0, -1.0)}
ANSWER = ((0, -1.0, 0.0, "exp"), (0, 0.0, 1.0, "cos"), (0, 0.0, 1.0, "sin"), (0, 1.0, 0.0, "exp"))
VARIANTS = [{"coeffs": (1.0, 0.0, 0.0, 0.0, -16.0)}, {"coeffs": (1.0, 0.0, 5.0, 0.0, 4.0)}, {"coeffs": (1.0, 0.0, -2.0, 0.0, 1.0)}]
TOL = 1e-6


def solve(coeffs=(1.0, 0.0, 0.0, 0.0, -1.0)):
    return basis(coeffs)


def check(coeffs=(1.0, 0.0, 0.0, 0.0, -1.0)):
    return basis_numeric(coeffs)
