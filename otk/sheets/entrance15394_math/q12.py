"""ข้อ 12 — (x − 1)²/16 − (y + 2)²/9 = 1 has foci (6, −2) and (−4, −2): 1/√13 and 19/√13.

``check`` finds the foci from the constant difference of distances."""
from math import hypot, sqrt

PARAMS = {'k': 199}
ANSWER = '1, 19'
VARIANTS = [{'k': 91}]


def solve(k=199):
    c = 5 * sqrt(k - 55) / 12
    return f'{abs(2 * c - 9):g}, {abs(2 * c + 9):g}'


def check(k=199):
    a2, b2 = (k - 55) / 9, (k - 55) / 16
    P = [(1 + sqrt(a2 * (1 + v * v / b2)), -2 + v) for v in (1, 3, 7)]
    c = next(j / 20 for j in range(1, 400) if j / 20 > sqrt(a2)
             and all(abs(hypot(x - 1 + j / 20, y + 2) - hypot(x - 1 - j / 20, y + 2) - 2 * sqrt(a2)) < 1e-9 for x, y in P))
    d = sorted(abs(2 * x + 3 * -2 - 5) for x in (1 + c, 1 - c))
    return f'{d[0]:g}, {d[1]:g}'
