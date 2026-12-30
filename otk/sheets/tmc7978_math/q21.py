"""ข้อ 21 — (p + q)/2 = 0.7q gives p = 0.4q, so the profit is 0.6/0.4 = 150%.

``check`` tries the costs for q = 1000; cut is the 30%."""
from fractions import Fraction

PARAMS = {'cut': 30}
ANSWER = 150
VARIANTS = [{'cut': 25}]


def solve(cut=30):
    p = 1 - Fraction(2 * cut, 100)                          # with q = 1
    return (1 - p) / p * 100


def check(cut=30):
    q = 1000
    for p in range(1, q):
        if Fraction(p + q, 2) == q - Fraction(cut * q, 100):
            return Fraction(100 * (q - p), p)

