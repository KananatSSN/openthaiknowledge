"""ข้อ 17 — y = ∛(x² + c) (c = 1): y′ = 2x/(3(x² + c)^{2/3}).

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""


from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 1.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"c": 3.0}, {"c": 0.5}, {"c": 8.0}]
TOL = 1e-6


def _y(c=1.0):
    return lambda x: (x * x + c) ** (1 / 3)


def solve(c=1.0):
    return tuple(2 * x / (3 * (x * x + c) ** (2 / 3)) for x in XS)


def check(c=1.0):
    return tuple(deriv(_y(c), x) for x in XS)


ANSWER = solve()
