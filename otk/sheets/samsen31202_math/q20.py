"""ข้อ 20 — 0.35 + 0.25 + 0.25 + 0.55 + 1.05 = 2.45 hours = 2 h 27 min (option 1).

The answer is the total in minutes. Times are in hundredths of an hour. ``check`` converts each chore to minutes first."""

from fractions import Fraction

PARAMS = {'t': (35, 25, 25, 55, 105)}
ANSWER = 147
VARIANTS = [{'t': (35, 25, 25, 55, 120)}, {'t': (50, 50)}, {'t': (10, 20, 30)}]


def solve(t=(35, 25, 25, 55, 105)):
    v = Fraction(sum(t) * 60, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(t=(35, 25, 25, 55, 105)):
    v = sum(Fraction(x, 100) * 60 for x in t)
    return int(v) if v.denominator == 1 else float(v)
