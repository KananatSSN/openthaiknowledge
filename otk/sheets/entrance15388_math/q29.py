"""ข้อ 29 — 10 marks are 0.4 of the deviation, so s = 25; the mean is 60.

``check`` works both out from the six scores."""
from fractions import Fraction as F

PARAMS = {'add': 0}                             # marks added to everybody
ANSWER = F(5, 12)
VARIANTS = [{'add': 40}, {'add': -10}]


def solve(add=0):
    s = F(40 - 30) / (F(-8, 10) - F(-12, 10))
    return s / (30 + add + F(12, 10) * s)


def check(add=0):
    d = [x + add for x in (30, 40, 45, 60, 85, 100)]
    m = sum(d) / 6
    return (sum((x - m) ** 2 for x in d) / 6) ** 0.5 / m
