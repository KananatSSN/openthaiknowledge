"""ข้อ 18 — 9 kg 500 g − 7 kg 800 g = 1 kg 700 g = 1.7 kg (option 4).

Each weight is (kg, g). The answer is the shortfall in kilograms. ``check`` subtracts in grams and splits the result."""

from fractions import Fraction

PARAMS = {'want': (9, 500), 'have': (7, 800)}
ANSWER = 1.7
VARIANTS = [{'have': (6, 250)}, {'want': (10, 0)}, {'want': (5, 200), 'have': (3, 650)}]


def solve(want=(9, 500), have=(7, 800)):
    v = want[0] - have[0] + Fraction(want[1] - have[1], 1000)
    return int(v) if v.denominator == 1 else float(v)


def check(want=(9, 500), have=(7, 800)):
    g = want[0] * 1000 + want[1] - have[0] * 1000 - have[1]
    kg, r = divmod(g, 1000)
    return kg + r / 1000
