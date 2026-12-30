"""ข้อ 25 — Six arcs of 120° with the radius 2r: 8πr.

``check`` measures the turning angles between the resting places; k is the 16 of 16√2."""
from fractions import Fraction
from cmath import phase, rect
from math import pi, sqrt

PARAMS = {'k': 16}
ANSWER = 8
VARIANTS = [{'k': 24}]


def solve(k=16):
    return Fraction(2 * k * k, 64)


def check(k=16):
    c = [rect(2, pi * i / 3) for i in range(6)]
    way = 0.0
    for i in range(6):
        P, L, N = c[i], c[i - 1], c[(i + 1) % 6]
        # the rolling circle touches P and a neighbour at the outer corner of an equilateral triangle
        a = max((P + (L - P) * rect(1, s * pi / 3) for s in (1, -1)), key=abs)
        b = max((P + (N - P) * rect(1, s * pi / 3) for s in (1, -1)), key=abs)
        way += 2 * abs(phase((b - P) / (a - P)))
    return round((k * sqrt(2) * pi / way) ** 2, 9)

