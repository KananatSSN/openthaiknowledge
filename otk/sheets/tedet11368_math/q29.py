"""ข้อ 29 — 20, 10, 5 and 15 g.

``check`` tries all weights; t is the weight on the left."""
from fractions import Fraction
from itertools import product

PARAMS = {'t': 60}
ANSWER = 50
VARIANTS = [{'t': 48}]


def solve(t=60):
    square = Fraction(t, 3)
    circle = square / 2
    half = (t - circle) / 2
    triangle = half - square
    star = half - 2 * triangle
    return circle + square + triangle + star


def check(t=60):
    good = []
    for circle, square, triangle in product(range(1, t), repeat=3):
        if square == 2 * circle and square + square + 2 * circle == t and circle + 2 * (square + triangle) == t:
            star = square + triangle - 2 * triangle
            good.append(circle + square + triangle + star)
    return good[0] if len(good) == 1 else None

