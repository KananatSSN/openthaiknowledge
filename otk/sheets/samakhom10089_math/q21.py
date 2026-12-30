"""ข้อ 21 — With t = log₂ x the inequality is t² < 4, so 1/4 < x < 4: 1 + 2 + 3 = 6.

``check`` tests the integers directly; d is the divisor 16."""
from math import log

PARAMS = {'d': 16}
ANSWER = 6
VARIANTS = [{'d': 512}]


def solve(d=16):
    # x < 2^√(log₂ d)
    top = 2 ** (log(d) / log(2)) ** 0.5
    return sum(x for x in range(1, 100) if x < top - 1e-9)


def check(d=16):
    return sum(x for x in range(1, 200) if x ** (1 + log(x) / log(0.5)) > x / d * (1 + 1e-9))
