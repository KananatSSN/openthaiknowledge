"""ข้อ 10 — the terms are −½ − 1/(2n), which rise towards −½.

``check`` takes the greatest of many terms."""
PARAMS = {'k': 1}                               # −k(1 + … + n)/n²
ANSWER = -0.5
TOL = 1e-4
VARIANTS = [{'k': 2}, {'k': 3}]


def solve(k=1):
    return -k / 2


def check(k=1):
    best, s = -1e9, 0
    for n in range(1, 40001):
        s += n
        best = max(best, -k * s / n ** 2)
    return best
