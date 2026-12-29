"""ข้อ 35 — f(x) = (x − 3)²/9, so f(−6) = 81/9 = 9.

``check`` finds a, b and c from f(0) = 1, f(3) = 0 and f(6) = 1."""
from fractions import Fraction

PARAMS = {'h': 3, 'c': 1, 'x': -6}
ANSWER = 9
VARIANTS = [{'x': 9}, {'h': 2, 'c': 8}, {'c': 3, 'x': -3}]


def solve(h=3, c=1, x=-6):
    return Fraction(c * (x - h) ** 2, h * h)


def check(h=3, c=1, x=-6):
    points = ((0, c), (h, 0), (2 * h, c))        # the third by symmetry
    total = Fraction(0)
    for i, (xi, yi) in enumerate(points):
        term = Fraction(yi)
        for j, (xj, _) in enumerate(points):
            if i != j:
                term *= Fraction(x - xj, xi - xj)
        total += term
    return total
