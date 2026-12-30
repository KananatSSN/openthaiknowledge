"""ข้อ 19 — 1,800 li at 90 li a day.

``check`` runs day by day; d is the head start in days."""
from fractions import Fraction

PARAMS = {'d': 12}
ANSWER = 20
VARIANTS = [{'d': 15}]


def solve(d=12):
    return Fraction(150 * d, 240 - 150)


def check(d=12):
    slow, fast, days = 150 * d, 0, 0
    while fast < slow:
        slow, fast, days = slow + 150, fast + 240, days + 1
    return days

