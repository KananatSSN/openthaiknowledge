"""ข้อ 5 — 27 / 0.6³.

``check`` lets the ball bounce from every height; h is the 27 cm."""
from fractions import Fraction

PARAMS = {'h': 27}
ANSWER = 125
VARIANTS = [{'h': 54}]


def solve(h=27):
    return h / Fraction(3, 5) ** 3


def check(h=27):
    for start in range(1, 5000):
        x = Fraction(start)
        for _ in range(3):
            x = x * 6 / 10
        if x == h:
            return start
    return None

