"""ข้อ 9 — a man does 1/22 a day, so 9 men and 6 women doing ½ a day make a woman 1/66; 5 men and 7 women do 1/3 a day: 3 days.

The answer is the days. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'team1': (9, 6), 'days1': 2, 'man': 22, 'team2': (5, 7)}
ANSWER = 3
VARIANTS = [{'team2': (2, 7)}, {'man': 33}, {'team2': (11, 0)}]
TOL = 1e-6


def solve(team1=(9, 6), days1=2, man=22, team2=(5, 7)):
    m = Fraction(1, man)
    w = (Fraction(1, days1) - team1[0] * m) / team1[1]
    v = 1 / (team2[0] * m + team2[1] * w)
    return int(v) if v.denominator == 1 else float(v)


def check(team1=(9, 6), days1=2, man=22, team2=(5, 7)):
    m = 1 / man
    w = (1 / days1 - team1[0] * m) / team1[1]
    v = 1 / (team2[0] * m + team2[1] * w)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
