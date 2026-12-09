"""ข้อ 1 — lim_{x→a} (a x − 1)/(x − 1/a) (a = 3): at x = a the denominator a − 1/a ≠ 0, so substitute: (a² − 1)/(a − 1/a) = a = 3.

The answer is 3. ``check`` evaluates around x = a (``_num.near``).
"""

from ._num import near

PARAMS = {"a": 3.0}
ANSWER = 3.0
VARIANTS = [{"a": 2.0}, {"a": 5.0}, {"a": -4.0}]
TOL = 1e-8


def solve(a=3.0):
    return (a * a - 1) / (a - 1 / a)


def check(a=3.0):
    return near(lambda x: (a * x - 1) / (x - 1 / a), a)
