"""ข้อ 3 — lim_{x→−a²} (a − √(−x))/(a² + x) (a = 1): with u = √(−x), (a − u)/(a² − u²) = 1/(a + u) → 1/(2a) = 1/2.

The answer is 1/(2a). ``check`` evaluates around x = −a² (``_num.near``).
"""

import math

from ._num import near

PARAMS = {"a": 1.0}
ANSWER = 0.5
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-8


def solve(a=1.0):
    return 1 / (2 * a)


def check(a=1.0):
    return near(lambda x: (a - math.sqrt(-x)) / (a * a + x), -a * a, 1e-4 * a * a)
