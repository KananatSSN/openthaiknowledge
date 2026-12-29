"""ข้อ 1 — 31 − 10√6 = (5 − √6)², so √(2x) = √6.

``check`` works x out from the printed equation."""
from math import sqrt

PARAMS = {'k': 6}                               # √(25 + k − 10√k)
ANSWER = 3
VARIANTS = [{'k': 10}]


def solve(k=6):
    return k / 2


def check(k=6):
    return (5 - sqrt(25 + k - 10 * sqrt(k))) ** 2 / 2
