"""ข้อ 17 — a + b = 50 and 5a − 2b = 40 give a = 20, b = 30 and ab = 600.

``half`` is half the sum, ``more`` the 40. ``check`` searches whole pairs."""
from fractions import Fraction

PARAMS = {'half': 25, 'more': 40}
ANSWER = 600
VARIANTS = [{'more': 5}, {'half': 18, 'more': 12}, {'half': 14, 'more': 0}]


def solve(half=25, more=40):
    small = Fraction(4 * half + more, 7)
    return small * (2 * half - small)


def check(half=25, more=40):
    return next(a * (2 * half - a) for a in range(half + 1) if 5 * a == 2 * (2 * half - a) + more)
