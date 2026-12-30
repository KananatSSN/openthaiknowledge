"""ข้อ 131 — X has mean 4 and variance 34 − 16 = 18, so Y = 2X − 1 has variance 4 · 18 = 72.

``check`` works on Y itself; k is the factor 2."""
from statistics import pvariance

PARAMS = {'k': 2}
ANSWER = 72
VARIANTS = [{'k': 3}]


def solve(k=2):
    data = (3, -1, 6, 6, 12, 0, 2, 5, 9, -2)
    return k * k * (sum(x * x for x in data) / 10 - (sum(data) / 10) ** 2)


def check(k=2):
    return float(pvariance([k * x - 1 for x in (3, -1, 6, 6, 12, 0, 2, 5, 9, -2)]))
