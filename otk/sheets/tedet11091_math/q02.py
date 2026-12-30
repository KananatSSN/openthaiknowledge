"""ข้อ 2 — Four fifths and one fifth.

``check`` uses coordinates; n is the length of AD in parts."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 6
VARIANTS = [{'n': 5.5}]


def solve(n=3):
    # with half the height 1: hexagon n + (n − 1), white part 1
    whole = Fraction(n) + Fraction(n) - 1
    return 10 * (whole - 2) / whole


def check(n=3):
    area = lambda p: abs(sum(a * d - b * c for (a, b), (c, d) in zip(p, p[1:] + p[:1]))) / 2
    white = area([(n - 0.5, 1), (n, 0), (n - 0.5, -1), (n - 1, 0)])
    grey = area([(0, 0), (0.5, 1), (n - 0.5, 1), (n - 1, 0), (n - 0.5, -1), (0.5, -1)])
    return round(10 * (grey - white) / (grey + white), 9)

