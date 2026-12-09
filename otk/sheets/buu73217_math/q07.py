"""ข้อ 7 — lim_{x→−∞} (a x − 2)/(b x + 1 + √(c x² − c)) (a = 4, b = 2, c = 9): for x < 0, √(c x²) = −√c x, so the ratio tends
to a/(b − √c) = 4/(2 − 3) = −4.

The answer is −4. ``check`` evaluates at x = −10⁸.
"""

import math

PARAMS = {"a": 4.0, "b": 2.0, "c": 9.0}
ANSWER = -4.0
VARIANTS = [{"a": 1.0}, {"b": 5.0}, {"c": 16.0, "b": 1.0}]
TOL = 1e-6


def solve(a=4.0, b=2.0, c=9.0):
    return a / (b - math.sqrt(c))


def check(a=4.0, b=2.0, c=9.0):
    x = -1e8
    return (a * x - 2) / (b * x + 1 + math.sqrt(c * x * x - c))
