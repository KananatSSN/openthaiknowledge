"""ข้อ 21 — 2 ≤ √x ≤ 4, so 4 ≤ x ≤ 16.

``check`` tests numbers on a grid."""
from math import sqrt

PARAMS = {'k': 3}                               # |k − √x| ≤ 1
ANSWER = 4
VARIANTS = [{'k': 1}]                           # [0, 4]
OPTIONS = ((0, 1), (1, 2), (2, 4), (4, 16))


def solve(k=3):
    ends = ((k - 1) ** 2, (k + 1) ** 2)
    return OPTIONS.index(ends) + 1 if ends in OPTIONS else 0


def check(k=3):
    xs = [j / 16 for j in range(16 * 40) if abs(k - sqrt(j / 16)) <= 1]
    ends = (xs[0], xs[-1])
    return next((i for i, e in enumerate(OPTIONS, 1) if e == ends), 0)
