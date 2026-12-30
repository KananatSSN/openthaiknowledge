"""ข้อ 28 — The area is (1/2)√(2013² − 363²) = (1/2) · 1980 = 990.

``check`` puts A on the X axis and uses the determinant; d is the product OA · OB."""
from math import sqrt

PARAMS = {'d': 363}
ANSWER = 990
VARIANTS = [{'d': 1188}]


def solve(d=363):
    return sqrt((2013 - d) * (2013 + d)) / 2


def check(d=363):
    r = sqrt(2013)
    x = d / r
    y = sqrt(2013 - x * x)
    return round(abs(r * y) / 2, 6)
