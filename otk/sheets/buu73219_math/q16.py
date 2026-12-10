"""ข้อ 16 — y = (x³ + 2x − c)/(x² + 1) (c = 4): by the quotient rule y′ = (x⁴ + x² + 2cx + 2)/(x² + 1)².

The answer is y′ at x = 0.0, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""


from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 4.0}
XS = (0.0, 1.0, 2.0)
VARIANTS = [{"c": 0.0}, {"c": -2.0}, {"c": 1.0}]
TOL = 1e-6


def _y(c=4.0):
    return lambda x: (x ** 3 + 2 * x - c) / (x * x + 1)


def solve(c=4.0):
    return tuple((x ** 4 + x * x + 2 * c * x + 2) / (x * x + 1) ** 2 for x in XS)


def check(c=4.0):
    return tuple(deriv(_y(c), x) for x in XS)


ANSWER = solve()
