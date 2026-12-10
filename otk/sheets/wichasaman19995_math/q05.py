"""ข้อ 5 — log₄ 25 = log₂ 5, so log₂ 40 − log₂ 5 = log₂ 8 = 3.

The answer is log₂ a − log₄ b. ``check`` changes base with natural logarithms."""

import math

PARAMS = {'a': 40, 'b': 25}
ANSWER = 3
VARIANTS = [{'a': 12, 'b': 9}, {'b': 100}, {'a': 96, 'b': 36}]


def solve(a=40, b=25):
    return math.log2(a / math.sqrt(b))


def check(a=40, b=25):
    return math.log(a) / math.log(2) - math.log(b) / math.log(4)
