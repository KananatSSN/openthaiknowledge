"""ข้อ 10 — ∫(3x² + 4x)(x³ + 2x² − 13)ⁿ dx (n = 99): with u = x³ + 2x² − 13, du = (3x² + 4x)dx, so u^{n+1}/(n + 1) + C.

The answer is the coefficient 1/(n + 1) on u^{n+1}. ``check`` compares the integrand with a numeric derivative of u^{n+1}
near the root of u (where the powers stay moderate) (buu73217 ``_num.deriv``).
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"n": 99}
ANSWER = 0.01
VARIANTS = [{"n": 1}, {"n": 4}, {"n": 20}]
TOL = 1e-6


def _u(x):
    return x ** 3 + 2 * x * x - 13


def solve(n=99):
    return 1 / (n + 1)


def check(n=99):
    x0 = 1.9                                        # u(1.9) ≈ 1.08
    return (3 * x0 * x0 + 4 * x0) * _u(x0) ** n / deriv(lambda x: _u(x) ** (n + 1), x0, 1e-4)
