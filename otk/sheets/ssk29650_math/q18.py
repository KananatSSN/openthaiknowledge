"""ข้อ 1.18 — 2/5 of 30 m is left, 12 m, which makes a square of side 3 m.

The answer is the side. ``check`` tries sides."""

from fractions import Fraction

PARAMS = {'rope': 30, 'cut': (3, 5)}
ANSWER = 3
VARIANTS = [{'rope': 40}, {'cut': (1, 5)}, {'rope': 20, 'cut': (1, 2)}]


def solve(rope=30, cut=(3, 5)):
    v = rope * (1 - Fraction(*cut)) / 4
    return int(v) if v.denominator == 1 else float(v)


def check(rope=30, cut=(3, 5)):
    left = rope - rope * cut[0] / cut[1]
    v = next(s / 2 for s in range(1, 1000) if 4 * s / 2 == left)
    return int(v) if v == int(v) else v
