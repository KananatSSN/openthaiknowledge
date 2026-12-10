"""ข้อ 7 — 300 kcal an hour for 90 minutes: 450 kcal.

The answer is the energy. ``check`` adds minute by minute."""

from fractions import Fraction

PARAMS = {'rate': 300, 'mins': 90}
ANSWER = 450
VARIANTS = [{'mins': 30}, {'rate': 240}, {'rate': 600, 'mins': 25}]


def solve(rate=300, mins=90):
    v = Fraction(rate * mins, 60)
    return int(v) if v.denominator == 1 else float(v)


def check(rate=300, mins=90):
    v = sum(rate / 60 for _ in range(mins))
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
