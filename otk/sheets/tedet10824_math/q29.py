"""ข้อ 29 — By congruent triangles DE = AC = 12 and EF = AB = 11.

``check`` draws the figure; c is AC = 12."""
from cmath import rect
from math import pi, sqrt

PARAMS = {'c': 12}
ANSWER = 61
VARIANTS = [{'c': 13}]


def solve(c=12):
    return 11 + 15 + c + 11 + c


def check(c=12):
    x = (225 + 121 - c * c) / 30
    A, B, C = complex(x, sqrt(121 - x * x)), 0, 15
    turn = rect(1, pi / 3)
    D = B + (A - B) * turn
    E = B + (C - B) * turn
    F = A + (C - A) * turn
    return round(abs(D - B) + 15 + abs(F - C) + abs(F - E) + abs(E - D), 9)

