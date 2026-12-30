"""ข้อ 4 — a = 10/400 = 1/40 and b = 5/100 = 1/20; at the height 5 the outer curve is at √200 = 14.14, so m = 4.14 > 80b = 4. The answer is the option number.

``check`` walks along the outer curve; h is the height of the inner canal."""
from fractions import Fraction
from math import sqrt

PARAMS = {'h': 5}
ANSWER = 4
VARIANTS = [{'h': 1}]


def solve(h=5):
    a, b = 10 / 400, h / 100
    m = sqrt(h / a) - 10
    good = [k for k, ok in enumerate((a > b, a == b, round(m) == 6, m > 80 * b), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)


def check(h=5):
    x = 0
    while 40 * h * 10 ** 6 > x * x:
        x += 1                                                 # in millimetres
    m = x / 1000 - 10
    a, b = Fraction(10, 400), Fraction(h, 100)
    good = [k for k, ok in enumerate((a > b, a == b, 5.5 < m < 6.5, m > 80 * b), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)

