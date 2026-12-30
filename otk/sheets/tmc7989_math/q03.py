"""ข้อ 3 — 1/A = 1/2 − 1/3, …, 1/Z = 1/27 − 1/28, so the sum is 1/2 − 1/28 = 13/28.

``check`` adds the 26 fractions; count is the 26."""
from fractions import Fraction

PARAMS = {'count': 26}
ANSWER = Fraction(13, 28)
VARIANTS = [{'count': 10}]


def solve(count=26):
    return Fraction(1, 2) - Fraction(1, count + 2)


def check(count=26):
    total = Fraction(0)
    for n in range(2, count + 2):
        letter = 1 / (Fraction(1, n) - Fraction(1, n + 1))
        total += 1 / letter
    return total

