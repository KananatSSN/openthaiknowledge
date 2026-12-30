"""ข้อ 15 — 11/18 = 0.6111….

``check`` divides digit by digit; n is the 11."""
from fractions import Fraction
from math import prod

PARAMS = {'n': 11}
ANSWER = 6
VARIANTS = [{'n': 13}]


def solve(n=11):
    x = Fraction(n, 18)
    first = int(10 * x)
    rest = 10 * x - first                        # 1/9 repeats 1, 2/9 repeats 2
    return first * int(9 * rest) ** 29


def check(n=11):
    digits, r = [], n
    for _ in range(30):
        r *= 10
        digits.append(r // 18)
        r %= 18
    return prod(digits)

