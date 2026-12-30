"""ข้อ 22 — The product is 10! = 3628800 = 10! · 1! = 7! · 6!, each in two orders: 4 pairs.

``check`` lists the pairs; n is the number."""
from fractions import Fraction
from math import factorial

PARAMS = {'n': 2 ** 8 * 3 ** 4 * 5 ** 2 * 7}
ANSWER = 4
VARIANTS = [{'n': 2 ** 7 * 3 ** 2 * 5}]


def solve(n=2 ** 8 * 3 ** 4 * 5 ** 2 * 7):
    total, a = 0, 1
    while factorial(a) <= n:
        rest, b = Fraction(n, factorial(a)), 1
        while rest > 1:
            b += 1
            rest /= b
        total += rest == 1
        a += 1
    return total


def check(n=2 ** 8 * 3 ** 4 * 5 ** 2 * 7):
    return sum(factorial(a) * factorial(b) == n for a in range(1, 15) for b in range(1, 15))

