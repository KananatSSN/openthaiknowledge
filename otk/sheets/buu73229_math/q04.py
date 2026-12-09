"""ข้อ 4 — lim_{x→−2}(x + 2)/(x² + x − 2) = lim 1/(x − 1) = −1/3.

The answer is −1/3. ``check`` evaluates around −2 (buu73217 ``_num.near``).
"""

from otk.sheets.buu73217_math._num import near

PARAMS = {"b": 1.0}
ANSWER = -1 / 3
VARIANTS = [{"b": 3.0}, {"b": -1.0}, {"b": 0.0}]
TOL = 1e-8


def solve(b=1.0):
    """Denominator (x + 2)(x − b): the limit is 1/(−2 − b)."""
    return 1 / (-2 - b)


def check(b=1.0):
    return near(lambda x: (x + 2) / (x * x + (2 - b) * x - 2 * b), -2.0)
