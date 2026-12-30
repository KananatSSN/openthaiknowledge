"""ข้อ 4 — 1.38 litres are gone.

``check`` pours glass by glass; g lists the glasses in millilitres."""
from fractions import Fraction

PARAMS = {'g': (370, 350, 280, 380)}
ANSWER = 620
VARIANTS = [{'g': (370, 350, 280, 400)}]


def solve(g=(370, 350, 280, 380)):
    return 1000 * (2 - sum(Fraction(x, 1000) for x in g))


def check(g=(370, 350, 280, 380)):
    left = 2000
    for x in g:
        left -= x
    return left

