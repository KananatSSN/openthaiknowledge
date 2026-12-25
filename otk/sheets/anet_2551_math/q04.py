"""ข้อ 4 — n divides 731 − 551 = 180 and 1093 − 2 − 551 = 540, so n = 180 and r = 11: 10/180 = 1/18.

``a``, ``b`` and ``c`` are the numbers. ``check`` tries every n."""
from fractions import Fraction
from math import gcd

PARAMS = {'a': 551, 'b': 731, 'c': 1093}
ANSWER = Fraction(1, 18)
VARIANTS = [{'a': 39, 'b': 90, 'c': 160}, {'a': 15, 'b': 27, 'c': 65}, {'a': 51, 'b': 101, 'c': 153}]


def solve(a, b, c):
    n = gcd(b - a, c - 2 - a)
    return Fraction(a % n - 1, n)


def check(a, b, c):
    n = max(n for n in range(1, c + 1) if a % n == b % n and c % n == a % n + 2)
    return Fraction(a % n - 1, n)
