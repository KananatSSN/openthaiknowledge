"""ข้อ 20 — The largest number is the mean of its neighbours, so all six are equal and x = y: 9/1.

``check`` lets the averages settle from unequal numbers; k is the 3 before y²."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 9
VARIANTS = [{'k': 5}]


def solve(k=3):
    return Fraction(2 + 4 + k, 3 - 4 + 2)


def check(k=3):
    near = {'A': 'BCD', 'B': 'ACE', 'C': 'ABF', 'D': 'AEF', 'E': 'BDF', 'F': 'CDE'}
    v = {p: 1.0 + i * i for i, p in enumerate(near)}
    for _ in range(400):
        for p in near:
            v[p] = (v[p] + sum(v[r] for r in near[p]) / 3) / 2
    x, y = v['A'] + v['B'] + v['C'], v['D'] + v['E'] + v['F']
    return round((2 * x * x + 4 * x * y + k * y * y) / (3 * x * x - 4 * x * y + 2 * y * y), 6)

