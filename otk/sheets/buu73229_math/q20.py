"""ข้อ 20 — y = 2x² − 3x + c at x = 0 (c = 4): y′(0) = −3: tangent y = −3x + 4, normal y = x/3 + 4.

The answer is ((tangent slope, intercept), (normal slope, intercept)). ``check`` differences y numerically.
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 4.0, "b": -3.0}
ANSWER = ((-3.0, 4.0), (1 / 3, 4.0))
VARIANTS = [{"c": 0.0}, {"b": 2.0}, {"b": 1.0, "c": -1.0}]
TOL = 1e-8


def solve(c=4.0, b=-3.0):
    return ((b, c), (-1 / b, c))


def check(c=4.0, b=-3.0):
    m = deriv(lambda x: 2 * x * x + b * x + c, 0.0)
    return ((m, c), (-1 / m, c))
