"""ข้อ 24 — 22 litres are a third, 44 are missing.

``check`` fills with the bucket; n is the number of glasses."""
from fractions import Fraction
from math import ceil

PARAMS = {'n': 10}
ANSWER = 11
VARIANTS = [{'n': 20}]


def solve(n=10):
    return ceil(Fraction(2 * (4 * 4000 + n * 600), 4000))


def check(n=10):
    water = 4 * 4000 + n * 600
    full, times = 3 * water, 0
    while water < full:
        water += 4000
        times += 1
    return times

