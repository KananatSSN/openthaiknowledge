"""ข้อ 3 — 2ˣ · 2ʸ = 20 − 18 = 2, so x + y = 1.

``check`` uses logarithms; b is the 3 in 3√2. The answer is x + y."""
from math import log2, sqrt

PARAMS = {'b': 3}
ANSWER = 1
TOL = 1e-9
VARIANTS = [{'b': 2}]


def solve(b=3):
    return log2(20 - 2 * b * b)


def check(b=3):
    return log2(2 * sqrt(5) - b * sqrt(2)) + log2(2 * sqrt(5) + b * sqrt(2))

