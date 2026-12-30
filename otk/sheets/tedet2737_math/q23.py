"""ข้อ 23 — 79.6 + 78.2 − 7 = 150.8 is twice the mean.

``check`` tries the number of boys; b is ten times the first mean."""
from fractions import Fraction

PARAMS = {'b': 796}
ANSWER = 754
VARIANTS = [{'b': 824}]


def solve(b=796):
    return (b + 782 - 70) // 2


def check(b=796):
    for boys in range(26):
        mean = Fraction(b, 10) - Fraction(7 * boys, 25)
        if mean + Fraction(7 * (25 - boys), 25) == Fraction(782, 10):
            return mean * 10

