"""ข้อ 13 — 4 pupils get 10 + 12 + 15.

``check`` tries the numbers of pupils; c is the 60."""
from fractions import Fraction
from math import gcd

PARAMS = {'c': 60}
ANSWER = 37
VARIANTS = [{'c': 64}]


def solve(c=60):
    return Fraction(40 + 48 + c, gcd(40, 48, c))


def check(c=60):
    n = max(n for n in range(1, 41) if 40 % n == 48 % n == c % n == 0)
    return 40 // n + 48 // n + c // n

