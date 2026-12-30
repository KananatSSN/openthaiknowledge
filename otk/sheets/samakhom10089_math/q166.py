"""ข้อ 166 — The class marks give 5385 + 5P = 94.5 · 60, so P = 57 and the class has 57 − 53 = 4.

``check`` tries each frequency; mean is the given mean."""
from fractions import Fraction

PARAMS = {'mean': 94.5}
ANSWER = 4
VARIANTS = [{'mean': 94.25}]


def solve(mean=94.5):
    return (60 * mean - 5385) / 5 - 53


def check(mean=94.5):
    known = 20 * 102 + 15 * 97 + 10 * 92 + 8 * 87
    return next(f for f in range(8) if Fraction(known + 82 * f + 77 * (7 - f), 60) == Fraction(mean))
