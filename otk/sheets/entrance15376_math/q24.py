"""ข้อ 24 — each log in a is 1/2, so a = 2; b = 36·216/1728 = 9/2.

``check`` evaluates the powers and logs."""
from fractions import Fraction as F
from math import log, log2

PARAMS = {'m': 6, 'n': 12}
ANSWER = 2.169925001442312
VARIANTS = [{'n': 6}, {'m': 3}]


def solve(m=6, n=12):
    return log2(F(m * m * m ** 3, n ** 3))


def check(m=6, n=12):
    a = sum(log(k) / log(k * k) for k in (2, 3, 4, 5))
    b = 4 ** log2(m) * m ** log2(8) * 8 ** -log2(n)
    return log(b) / log(a)
