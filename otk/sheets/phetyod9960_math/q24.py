"""ข้อ 24 — 2 + log₂3 lies in [3, 4), so f moves it to 3 + log₂3: 48/(8 · 3) = 2.

``check`` follows the rule numerically."""
from math import log2

PARAMS = {'m': 3}
ANSWER = 2
VARIANTS = [{'m': 5}]


def solve(m=3):
    power = 4 * m
    while power < 16:
        power *= 2
    return 48 / power


def check(m=3):
    def f(x):
        return 0.5 ** x if x >= 4 else f(x + 1)
    return 48 * f(2 + log2(m))
