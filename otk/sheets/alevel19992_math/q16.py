"""ข้อ 16 — With replacement: 4/10 · 6/10 · 6/10 = 18/125.

``check`` lists every run of three draws."""
from fractions import Fraction
from itertools import product

PARAMS = {'red': 4, 'blue': 3, 'yellow': 3}
ANSWER = Fraction(18, 125)
VARIANTS = [{'red': 2}, {'blue': 5}, {'red': 1, 'yellow': 6}]


def solve(red=4, blue=3, yellow=3):
    n = red + blue + yellow
    return Fraction(red * (n - red) ** 2, n ** 3)


def check(red=4, blue=3, yellow=3):
    balls = 'R' * red + 'B' * blue + 'Y' * yellow
    runs = list(product(balls, repeat=3))
    return Fraction(sum(a == 'R' and b != 'R' and c != 'R' for a, b, c in runs), len(runs))
