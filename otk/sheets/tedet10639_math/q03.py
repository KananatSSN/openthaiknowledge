"""ข้อ 3 — EFH is half a square and the shaded part a quarter.

``check`` takes the areas from coordinates; k is the factor 1 of the side of EFGH."""
from math import sqrt

PARAMS = {'k': 1}
ANSWER = 2
VARIANTS = [{'k': 1.2}]


def solve(k=1):
    return round((k * k / 2) / (0.5 - k * k / 4), 9)


def check(k=1):
    half = k / sqrt(2)                           # half the diagonal of EFGH, B = (0, 0)
    area = lambda *p: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2
    E, F, H = (0, half), (-half, 0), (half, 0)
    return round(area(E, F, H) / area((0, 1), E, H, (1, 0)), 9)

