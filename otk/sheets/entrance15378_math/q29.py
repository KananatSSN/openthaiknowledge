"""ข้อ 29 — f = 2x, so g = 2 + 2/x³ and h = 2x − 1/x²; h(2) − h(1) = 3.75 − 1.

``check`` adds g up in thin strips from 1 to 2."""
PARAMS = {'k': 2}
ANSWER = 2.75
TOL = 1e-6
VARIANTS = [{'k': 4}, {'k': -2}]


def solve(k=2):
    return 2 + k * (1 - 1 / 4) / 2


def check(k=2):
    n = 4000
    return sum(2 + k / (1 + (i + 0.5) / n) ** 3 for i in range(n)) / n
