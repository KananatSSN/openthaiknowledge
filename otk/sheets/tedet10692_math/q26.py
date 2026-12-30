"""ข้อ 26 — The results −1/2, 1/3, 2, −3 repeat.

``check`` runs the program; k is the place 199."""
from fractions import Fraction

PARAMS = {'k': 199}
ANSWER = 4
VARIANTS = [{'k': 200}]


def solve(k=199):
    loop = (Fraction(-1, 2), Fraction(1, 3), Fraction(2), Fraction(-3))
    return loop[(99 - 1) % 4] * loop[(k - 1) % 4]


def check(k=199):
    top, low = -1, 2                             # a = top/low
    seen = {}
    for n in range(1, 201):
        seen[n] = Fraction(top, low)
        top, low = low + top, low - top
    return seen[99] * seen[k]

