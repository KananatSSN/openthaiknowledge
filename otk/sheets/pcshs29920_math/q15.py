"""ข้อ 2.5 — a die has 1 + 2 + … + 6 = 21 pips, each a half ball of radius 0.2: 21·(2/3)(22/7)(0.008) = 0.352, so a die keeps
7.648 cm³ and 1000 dice 7648.

The answer is the volume. ``check`` counts pips from a die's faces."""

from fractions import Fraction

PARAMS = {'side': 2, 'd': (2, 5), 'n': 1000}
ANSWER = 7648
VARIANTS = [{'n': 500}, {'side': 3}, {'d': (1, 5)}]


def solve(side=2, d=(2, 5), n=1000):
    r = Fraction(*d) / 2
    v = n * (side ** 3 - 21 * Fraction(2, 3) * Fraction(22, 7) * r ** 3)
    return int(v) if v.denominator == 1 else float(v)


def check(side=2, d=(2, 5), n=1000):
    faces = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (-1, 1), (1, -1), (1, 1)],
             5: [(-1, -1), (-1, 1), (0, 0), (1, -1), (1, 1)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}
    pips = sum(len(p) for p in faces.values())
    r = Fraction(d[0], d[1]) / 2
    hole = Fraction(4, 3) * Fraction(22, 7) * r ** 3 / 2
    v = n * (Fraction(side) ** 3 - pips * hole)
    return int(v) if v.denominator == 1 else float(v)
