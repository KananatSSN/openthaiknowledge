"""ข้อ 9 — lim_{x→a}(x² + (c − a)x − c a)/(x² − a x) (a = 2, c = 10) = lim (x + c)/x = (a + c)/a = 6.

The answer is 6. ``check`` evaluates around x = a (buu73217 ``_num.near``).
"""

from otk.sheets.buu73217_math._num import near

PARAMS = {"a": 2.0, "c": 10.0}
ANSWER = 6.0
VARIANTS = [{"a": 1.0}, {"c": -4.0}, {"a": 5.0, "c": 3.0}]
TOL = 1e-8


def solve(a=2.0, c=10.0):
    return (a + c) / a


def check(a=2.0, c=10.0):
    return near(lambda x: (x * x + (c - a) * x - c * a) / (x * x - a * x), a)
