"""ข้อ 15 — 4 cuts and 3 rests.

``check`` goes piece by piece; n is the number of pieces."""
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = 711
VARIANTS = [{'n': 6}]


def solve(n=5):
    return 60 * ((n - 1) * Fraction(12, 5) + (n - 2) * Fraction(3, 4))


def check(n=5):
    seconds, pieces = 0, 1
    while pieces < n:
        if pieces > 1:
            seconds += 45
        seconds += 2 * 60 + 24
        pieces += 1
    return seconds

