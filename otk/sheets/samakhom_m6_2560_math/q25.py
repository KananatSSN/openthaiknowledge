"""ข้อ 25 — for each a one last digit of b fits, and each last digit is on 10 of the 100 numbers: 1/10.

The key prints 1, but its working gives 0.1. ``n`` is the 100 and ``base`` the 7. ``check`` tries all pairs."""
from fractions import Fraction

PARAMS = {'n': 100, 'base': 7}
ANSWER = Fraction(1, 10)
VARIANTS = [{'base': 3}, {'n': 12}, {'n': 25, 'base': 2}]


def solve(n, base):
    last = [0] * 10
    for b in range(1, n + 1):
        last[b % 10] += 1
    good, power = 0, 1
    for _ in range(n):
        power = power * base % 10
        good += last[-power % 10]
    return Fraction(good, n * n)


def check(n, base):
    return Fraction(sum((base ** a + b) % 10 == 0 for a in range(1, n + 1) for b in range(1, n + 1)), n * n)
