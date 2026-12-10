"""ข้อ 10 — a half-circle track of diameter 28 is 44 + 28 = 72 m a lap; 4 laps in 27 minutes is 288 m, so 640 m an hour.

The answer is the metres in an hour with π = 22/7. ``check`` runs lap by lap."""

from fractions import Fraction

PARAMS = {'d': 28, 'laps': 4, 'mins': 27}
ANSWER = 640
VARIANTS = [{'mins': 24}, {'d': 14}, {'laps': 6, 'mins': 36}]


def solve(d=28, laps=4, mins=27):
    lap = Fraction(22, 7) * d / 2 + d
    v = lap * laps * 60 / mins
    return int(v) if v.denominator == 1 else float(v)


def check(d=28, laps=4, mins=27):
    lap = 22 / 7 * d / 2 + d
    v = lap * laps / mins * 60
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
