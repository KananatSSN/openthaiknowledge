"""ข้อ 5 — one churro weighs 28 3/16 + 70 7/8 + 7 1/4 + 30 = 136 5/16 g, four weigh 545.25 g: the box is 14.75 g.

The answer is the box's weight. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'parts': ((28, 3, 16), (70, 7, 8), (7, 1, 4), (30, 0, 1)), 'n': 4, 'total': 560}
ANSWER = 14.75
VARIANTS = [{'total': 600}, {'n': 3, 'total': 420}, {'parts': ((28, 3, 16), (70, 7, 8), (7, 3, 4), (30, 0, 1))}]
TOL = 1e-9


def solve(parts=((28, 3, 16), (70, 7, 8), (7, 1, 4), (30, 0, 1)), n=4, total=560):
    one = sum(w + Fraction(a, b) for w, a, b in parts)
    return float(total - n * one)


def check(parts=((28, 3, 16), (70, 7, 8), (7, 1, 4), (30, 0, 1)), n=4, total=560):
    return total - n * sum(w + a / b for w, a, b in parts)
