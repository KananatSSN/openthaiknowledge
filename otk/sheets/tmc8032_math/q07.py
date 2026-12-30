"""ข้อ 7 — a = 2/3 + 4/3 = 2 and b = (2/3)(4/3) = 8/9: the difference is 10/9.

``check`` evaluates the logarithms; n is the 16."""
from math import log, log2

PARAMS = {'n': 16}
ANSWER = 10 / 9
VARIANTS = [{'n': 64}]


def solve(n=16):
    k = log2(n)
    return 2 / 3 + k / 3 - 2 * k / 9


def check(n=16):
    a = log(9) / log(27) + log(n) / log(8)
    b = log(9) / log(8) * log(n) / log(27)
    return a - b
