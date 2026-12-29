"""ข้อ 60 — the terms are 1/√n − 1/√(n + 1), so a = 1 and the coefficient is C(10, 8).

``check`` adds many terms, puts the tail back and multiplies the brackets out."""
from math import comb, sqrt

PARAMS = {'start': 1, 'power': 8}
ANSWER = 45
TOL = 1e-6
VARIANTS = [{'power': 7}, {'start': 4}]


def solve(start=1, power=8):
    return comb(10, power) * (1 / sqrt(start)) ** (10 - power)


def check(start=1, power=8):
    N = 20000
    a = sum((sqrt(n + 1) - sqrt(n)) / sqrt(n * (n + 1)) for n in range(start, N)) + 1 / sqrt(N)
    p = [1.0]
    for _ in range(10):
        p = [x + a * y for x, y in zip([0.0] + p, p + [0.0])]
    return p[power]
