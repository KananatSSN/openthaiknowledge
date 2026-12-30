"""ข้อ 22 — 4500 · 160/90 = 8000 and 4500 · 125/90 = 6250: the difference is 1750 baht.

``check`` keeps the real income fixed; pay is the salary of 2533."""
from fractions import Fraction

PARAMS = {'pay': 4500}
ANSWER = 1750
VARIANTS = [{'pay': 7200}]


def solve(pay=4500):
    return pay * (160 - 125) / 90


def check(pay=4500):
    real = Fraction(pay * 100, 90)
    return float(real * 160 / 100 - real * 125 / 100)
