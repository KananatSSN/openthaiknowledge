"""ข้อ 26 — Black weighs 3, striped 2 and flower 1.

``check`` tries weights; n is the number of striped marbles."""
from fractions import Fraction

PARAMS = {'n': 1}
ANSWER = 2
VARIANTS = [{'n': 3}]


def solve(n=1):
    striped = Fraction(1)
    black = 3 * striped / 2
    return n * striped / (black - striped)


def check(n=1):
    for f in range(1, 20):
        for s in range(1, 40):
            b = f + s
            if 3 * s == 2 * b and n * s % f == 0:
                return n * s // f
    return None

