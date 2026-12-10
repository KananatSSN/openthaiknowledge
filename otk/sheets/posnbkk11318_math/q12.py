"""ข้อ 12 — 20 equally likely picks; all-different picks: (R, Y, ·) 3, (W, R, ·) 3, (W, Y, ·) 3, so 9/20.

The answer is the probability. ``solve`` counts by the first two boxes; ``check`` lists all picks."""

from fractions import Fraction

PARAMS = {'boxes': (('R', 'W'), ('R', 'Y'), ('W', 'R', 'Y', 'B', 'P'))}
ANSWER = 0.45
VARIANTS = [{'boxes': (('R', 'W'), ('R', 'W'), ('W', 'R', 'Y'))}, {'boxes': (('R', 'G'), ('R', 'Y'), ('W', 'R', 'Y', 'B'))}, {'boxes': (('A', 'B', 'C'), ('A', 'B'), ('A', 'B', 'C', 'D'))}]


def solve(boxes=(('R', 'W'), ('R', 'Y'), ('W', 'R', 'Y', 'B', 'P'))):
    b1, b2, b3 = boxes
    good = sum(len(b3) - len(set(b3) & {x, y}) for x in b1 for y in b2 if x != y)
    v = Fraction(good, len(b1) * len(b2) * len(b3))
    return int(v) if v.denominator == 1 else float(v)


def check(boxes=(('R', 'W'), ('R', 'Y'), ('W', 'R', 'Y', 'B', 'P'))):
    from itertools import product
    picks = list(product(*boxes))
    v = Fraction(sum(1 for p in picks if len(set(p)) == 3), len(picks))
    return int(v) if v.denominator == 1 else float(v)
