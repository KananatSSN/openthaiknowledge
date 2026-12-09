"""ข้อ 15 — lim_{x→∞}(8 − x)/(x + √(a x² − x + 1)) (a = 4) = −1/(1 + √a) = −1/3.

The answer is −1/(1 + √a). ``check`` evaluates at x = 10⁹.
"""

import math

PARAMS = {"a": 4.0}
ANSWER = -1 / 3
VARIANTS = [{"a": 1.0}, {"a": 9.0}, {"a": 2.0}]
TOL = 1e-7


def solve(a=4.0):
    return -1 / (1 + math.sqrt(a))


def check(a=4.0):
    x = 1e9
    return (8 - x) / (x + math.sqrt(a * x * x - x + 1))
