"""ข้อ 17 — The triangle has a right angle, so the height on 15 is 9 · 12/15 = 7.2.

``check`` uses Heron's formula; sides are the three sides."""
from math import sqrt

PARAMS = {'sides': (9, 12, 15)}
ANSWER = 7.2
TOL = 1e-6
VARIANTS = [{'sides': (6, 8, 10)}]


def solve(sides=(9, 12, 15)):
    a, b, c = sides
    return a * b / c


def check(sides=(9, 12, 15)):
    s = sum(sides) / 2
    a, b, c = sides
    return 2 * sqrt(s * (s - a) * (s - b) * (s - c)) / c

