"""ข้อ 11 — lim_{x→−a}(x³ + a³)/((x + a)(x − 3)) (a = 2: (x³ + 8)/(x² − x − 6)) = lim (x² − 2x + 4)/(x − 3) = −12/5.

The answer is the limit. ``check`` evaluates the expression next to the point (buu73217 ``_num.near``).
"""


from otk.sheets.buu73217_math._num import near

PARAMS = {"a": 2.0}
ANSWER = -12 / 5
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 0.5}]
TOL = 1e-6


def solve(a=2.0):
    return 3 * a * a / (-a - 3)           # (x² − ax + a²)/(x − 3) at x = −a


def check(a=2.0):
    return near(lambda x: (x ** 3 + a ** 3) / ((x + a) * (x - 3)), -a)
