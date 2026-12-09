"""ข้อ 4 — lim_{x→3}(x² − x − 6)/(2x³ − 18x) = lim (x + 2)/(2x(x + 3)) = 5/36. Variants move the point a: the
cancelled form (a + 2)/(2a(a + 3)) is the limit at any a ≠ 0, −3.

The answer is 5/36. ``check`` evaluates around a (buu73217 ``_num.near``).
"""

from otk.sheets.buu73217_math._num import near

PARAMS = {"a": 3.0}
ANSWER = 5 / 36
VARIANTS = [{"a": 1.0}, {"a": -1.0}, {"a": 5.0}]
TOL = 1e-6


def solve(a=3.0):
    return (a + 2) / (2 * a * (a + 3))


def check(a=3.0):
    return near(lambda x: (x * x - x - 6) / (2 * x ** 3 - 18 * x), a)
