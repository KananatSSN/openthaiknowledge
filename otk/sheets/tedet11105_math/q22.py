"""ข้อ 22 — 75 and 45 pages.

``check`` tries the number of pages; s is the first page of the second reader."""
from fractions import Fraction

PARAMS = {'s': 151}
ANSWER = 195
VARIANTS = [{'s': 141}]


def solve(s=151):
    less = Fraction(s - 121, 2) * 3
    return s - 1 + less


def check(s=151):
    return next(n for n in range(s, 9999) if 3 * (n - 120) == 5 * (n - s + 1))

