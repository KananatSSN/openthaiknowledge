"""ข้อ 6 — P(2, −3) and (−1, 1) give slope −4/3, so ℓ₂ has slope 3/4: 3x − 4y + 9 = 0 and b + c = 5.

``check`` solves for b from the right angle and for c from the point."""
from fractions import Fraction

PARAMS = {'D': -4, 'E': 6, 'on': (-1, 1), 'through': (5, 6)}
ANSWER = 5
VARIANTS = [{'through': (1, 2)}, {'on': (5, 3), 'through': (0, 1)}]


def solve(D=-4, E=6, on=(-1, 1), through=(5, 6)):
    h, k = Fraction(-D, 2), Fraction(-E, 2)
    dx, dy = on[0] - h, on[1] - k       # ℓ₂: dx·x + dy·y = constant, scaled so that x has 3
    b = 3 * dy / dx
    return b - 3 * through[0] - b * through[1]


def check(D=-4, E=6, on=(-1, 1), through=(5, 6)):
    h, k = Fraction(-D, 2), Fraction(-E, 2)
    slope = -(on[0] - h) / (on[1] - k)
    x0, y0 = through
    x1, y1 = x0 + 1, y0 + slope         # a second point on ℓ₂
    b = Fraction(-3 * (x1 - x0)) / (y1 - y0)
    c = -3 * x1 - b * y1
    assert 3 * x0 + b * y0 + c == 0
    return b + c
