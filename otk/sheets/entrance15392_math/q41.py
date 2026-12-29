"""ข้อ 41 — From 2528: b = 90/10 = 9 and a = 34, so 2535 gives 34 + 9·7 = 97.

``check`` solves the normal equations with the years themselves."""
from fractions import Fraction as F

PARAMS = {'year': 2535}
ANSWER = 97
VARIANTS = [{'year': 2533}]


def solve(year=2535):
    return 34 + 9 * (year - 2528)


def check(year=2535):
    X, Y = range(2526, 2531), (20, 30, 20, 40, 60)
    sx, sy, sxx, sxy = sum(X), sum(Y), sum(x * x for x in X), sum(x * y for x, y in zip(X, Y))
    b = F(5 * sxy - sx * sy, 5 * sxx - sx * sx)
    return float((sy - b * sx) / 5 + b * year)
