"""ข้อ 22 — 3/7 = 1/3 + 1/11 + 1/231.

``check`` tries the denominators one after another; n is the 3 in 3/7."""
from fractions import Fraction
from math import ceil

PARAMS = {'n': 3}
ANSWER = 245
VARIANTS = [{'n': 5}]


def solve(n=3):
    x, total = Fraction(n, 7), 0
    while x:
        d = ceil(1 / x)
        total += d
        x -= Fraction(1, d)
    return total


def check(n=3):
    a, b, d, used = n, 7, 1, []
    while a:
        while a * d < b:                         # 1/d is still larger than a/b
            d += 1
        used.append(d)
        a, b = a * d - b, b * d
    return sum(used)

