"""ข้อ 2 — 4⁸ = 2¹⁶ > 2¹² and 9⁴ = 3⁸ < 4⁸. The answer is the option number.

``check`` works the numbers out; e is the 8."""
from math import log

PARAMS = {'e': 8}
ANSWER = 3
VARIANTS = [{'e': 5}]


def solve(e=8):
    v = [12 * log(2), 7 * log(3), e * log(4), 4 * log(9)]
    return v.index(max(v)) + 1


def check(e=8):
    v = [2 ** 12, 3 ** 7, 4 ** e, 9 ** 4]
    return max(range(4), key=lambda k: v[k]) + 1

