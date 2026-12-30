"""ข้อ 1 — 2/(√3 + 1) = √3 − 1, so the value is 1 at the third level and again at the top: T = 1.

``check`` evaluates the fraction in the form a + b√3; n is the 2 of the upper fraction."""
from fractions import Fraction
from math import sqrt

PARAMS = {'n': 2}
ANSWER = 1
VARIANTS = [{'n': 3}]


def solve(n=2):
    # n is the 2 in the upper fraction: T = 1/(√3 − n/(√3 + 1)), rounded
    return round(1 / (sqrt(3) - n / (sqrt(3) + 1)), 9)


def check(n=2):
    def over(k, v):                                    # k/(a + b√3)
        a, b = v
        d = a * a - 3 * b * b
        return Fraction(k * a) / d, Fraction(-k * b) / d
    one = Fraction(1)
    low = over(2, (one, one))
    inner = over(1, (-low[0], one - low[1]))
    middle = over(n, (inner[0], one + inner[1]))
    a, b = over(1, (-middle[0], one - middle[1]))
    return round(float(a) + float(b) * sqrt(3), 9)
