"""ข้อ 21 — sin 60° + cos 30° = √3 and log₃ √3 = 1/2. The key has 3.

``check`` evaluates the expression."""
from math import atan, cos, log, sin, sqrt

PARAMS = {'base': 3}
ANSWER = 0.5
VARIANTS = [{'base': 9}]


def solve(base=3):
    return 0.5 * log(3) / log(base)


def check(base=3):
    return log(sin(atan(sqrt(3))) + cos(atan(1 / sqrt(3))), base)
