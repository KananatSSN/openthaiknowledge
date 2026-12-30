"""ข้อ 7 — 15 litres a minute.

``check`` fills minute by minute; v is the size of the tank."""
from fractions import Fraction

PARAMS = {'v': 600}
ANSWER = 40
VARIANTS = [{'v': 750}]


def solve(v=600):
    return Fraction(v, 7 + 8)


def check(v=600):
    minutes = water = 0
    while water < v:
        water += 7 + 8
        minutes += 1
    return minutes

