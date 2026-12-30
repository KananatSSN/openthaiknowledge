"""ข้อ 16 — 2, 4.5 and 6 litres.

``check`` tries the amount in C; s is the sum in millilitres."""
from fractions import Fraction

PARAMS = {'s': 12500}
ANSWER = 6
VARIANTS = [{'s': 17500}]


def solve(s=12500):
    c = Fraction(s - 500 - 500 - 1500, 5)
    return (2 * c + 500 + 1500) / 1000


def check(s=12500):
    for c in range(0, s, 10):
        b = 2 * c + 500
        a = b + 1500
        if a + b + c == s:
            return a / 1000

