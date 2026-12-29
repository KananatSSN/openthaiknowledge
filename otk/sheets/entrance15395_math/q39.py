"""ข้อ 39 — From 2522: ŷ = 4.4 + 1.8x, so 2525 gives 9.8 for the year and 4.9 for half of it.

``check`` solves the normal equations with the years themselves."""
from fractions import Fraction as F

PARAMS = {'year': 2525}
ANSWER = 4.9
VARIANTS = [{'year': 2526}]


def solve(year=2525):
    return (4.4 + 1.8 * (year - 2522)) / 2


def check(year=2525):
    X, Y = range(2520, 2525), (1, 3, 4, 5, 9)
    sx, sy, sxx, sxy = sum(X), sum(Y), sum(x * x for x in X), sum(x * y for x, y in zip(X, Y))
    b = F(5 * sxy - sx * sy, 5 * sxx - sx * sx)
    return float((sy - b * sx) / 5 + b * year) / 2
