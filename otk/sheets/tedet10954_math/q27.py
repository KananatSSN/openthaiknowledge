"""ข้อ 27 — The Fridays are 6, 13, 20 and 27.

``check`` tries the weekday of 1 May; s is the sum for the Fridays."""
from fractions import Fraction

PARAMS = {'s': 66}
ANSWER = 75
VARIANTS = [{'s': 62}]


def solve(s=66):
    f = Fraction(s - 42, 4)
    first = (f + 2 - 1) % 7 + 1
    return sum(range(int(first), 32, 7))


def check(s=66):
    for w in range(7):
        days = {j: [d for d in range(1, 32) if (d + w) % 7 == j] for j in range(7)}
        if sum(days[5]) == s:
            return sum(days[0])
    return None

