"""ข้อ 29 — Each number is the sum of two numbers in the row above; ★ is 2 · 15.

``check`` counts with the choice of 4 out of 6; k is the place 5."""
from math import comb

PARAMS = {'k': 5}
ANSWER = 30
VARIANTS = [{'k': 4}]


def solve(k=5):
    row = [2]
    for _ in range(6):
        row = [2] + [a + b for a, b in zip(row, row[1:])] + [2]
    return row[k - 1]


def check(k=5):
    return 2 * comb(6, k - 1)

