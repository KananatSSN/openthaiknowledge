"""ข้อ 7 — Judy's rate is 5/22 − 1/11 = 3/22 of the job an hour: 7 h 20 min from 08.30 ends at 15.50.

The answer is the finishing time in minutes after midnight (950). ``check`` works in minutes."""

from fractions import Fraction

PARAMS = {'both': (22, 5), 'nick': 11, 'start': 510}
ANSWER = 950
VARIANTS = [{'nick': 12}, {'start': 480}, {'both': (4, 1), 'nick': 12}]


def solve(both=(22, 5), nick=11, start=510):
    judy = 1 / Fraction(*both) - Fraction(1, nick)
    v = start + 60 / judy
    return int(v) if v.denominator == 1 else float(v)


def check(both=(22, 5), nick=11, start=510):
    rate = 1 / (both[0] / both[1]) - 1 / nick
    v = start + 60 / rate
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
