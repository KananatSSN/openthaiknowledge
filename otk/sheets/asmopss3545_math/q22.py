"""ข้อ 22 — The sum of the roots is (3 ln 6 − 5 ln 2)/(2 ln 2) = ln(27/4)/ln 4, so ab = 27 with b = 4 (other a, b give the same quotient; the natural pair is meant).

``check`` solves the quadratic equation for the roots."""
from math import exp, log, sqrt

PARAMS = {'m': 3}                               # 6^(mx + 7)
ANSWER = 27
VARIANTS = [{'m': 2}]


def solve(m=3):
    return 6 ** m / 2 ** 5 * 2 ** 2


def check(m=3):
    a, b, c = 2 * log(2), 5 * log(2) - m * log(6), -3 * log(2) - 7 * log(6)
    root = sqrt(b * b - 4 * a * c)
    roots = [(-b + root) / 2 / a, (-b - root) / 2 / a]
    for x in roots:
        assert abs((2 * x * x + 5 * x - 3) * log(2) - (m * x + 7) * log(6)) < 1e-9
    return exp(sum(roots) * log(4)) * 4
