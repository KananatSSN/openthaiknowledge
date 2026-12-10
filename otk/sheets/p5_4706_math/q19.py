"""ข้อ 19 — 460 g a day for 7 days is 3,220 g = 3.22 kg (option 2).

The answer is the total in kilograms. ``check`` adds day by day in grams."""

from fractions import Fraction

PARAMS = {'g': 460, 'days': 7}
ANSWER = 3.22
VARIANTS = [{'days': 9}, {'g': 380}, {'g': 725, 'days': 4}]


def solve(g=460, days=7):
    v = Fraction(g * days, 1000)
    return int(v) if v.denominator == 1 else float(v)


def check(g=460, days=7):
    t = 0
    for _ in range(days):
        t += g
    kg, r = divmod(t, 1000)
    return kg + r / 1000
