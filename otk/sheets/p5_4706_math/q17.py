"""ข้อ 17 — 8 kg 500 g + 9 kg 750 g = 18 kg 250 g = 18.25 kg (option 1).

Each weight is (kg, g). The answer is the total in kilograms. ``check`` adds in grams and splits the result."""

from fractions import Fraction

PARAMS = {'a': (8, 500), 'b': (9, 750)}
ANSWER = 18.25
VARIANTS = [{'b': (6, 800)}, {'a': (12, 350)}, {'a': (3, 450), 'b': (4, 675)}]


def solve(a=(8, 500), b=(9, 750)):
    v = a[0] + b[0] + Fraction(a[1] + b[1], 1000)
    return int(v) if v.denominator == 1 else float(v)


def check(a=(8, 500), b=(9, 750)):
    g = a[0] * 1000 + a[1] + b[0] * 1000 + b[1]
    kg, r = divmod(g, 1000)
    return kg + r / 1000
