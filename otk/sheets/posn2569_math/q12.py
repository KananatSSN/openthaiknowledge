"""ข้อ 12 — of the 2·2·5 = 20 draws, (red, red) fails and each of the other three first pairs leaves 3 good colours in box 3: 9/20.

The answer is the probability for the boxes' colour lists. ``solve`` counts per first pair; ``check`` lists every draw."""

from fractions import Fraction

PARAMS = {'boxes': (('R', 'W'), ('R', 'Y'), ('W', 'R', 'Y', 'B', 'P'))}
ANSWER = 0.45
VARIANTS = [{'boxes': (('R', 'W'), ('R', 'Y'), ('W', 'R', 'Y', 'B'))}, {'boxes': (('R', 'W', 'G'), ('R', 'Y'), ('W', 'R', 'Y', 'B', 'P'))}, {'boxes': (('R', 'W'), ('W', 'Y'), ('W', 'R', 'Y', 'B', 'P', 'G'))}]


def solve(boxes=(('R', 'W'), ('R', 'Y'), ('W', 'R', 'Y', 'B', 'P'))):
    b1, b2, b3 = boxes
    good = 0
    for x in b1:
        for y in b2:
            if x != y:
                good += len(b3) - len({x, y} & set(b3))
    v = Fraction(good, len(b1) * len(b2) * len(b3))
    return int(v) if v.denominator == 1 else float(v)


def check(boxes=(('R', 'W'), ('R', 'Y'), ('W', 'R', 'Y', 'B', 'P'))):
    from itertools import product
    draws = list(product(*boxes))
    v = Fraction(sum(1 for d in draws if len(set(d)) == 3), len(draws))
    return int(v) if v.denominator == 1 else float(v)
