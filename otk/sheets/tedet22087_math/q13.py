"""ข้อ 13 — 0.4 · 82.5.

``check`` adds two fifths; t is ten times the weight of the father."""
from fractions import Fraction

PARAMS = {'t': 825}
ANSWER = 33
VARIANTS = [{'t': 800}]


def solve(t=825):
    return t * 4 // 100


def check(t=825):
    fifth = Fraction(t, 10) / 5
    return fifth + fifth

