"""ข้อ 38 — f = (x + 1)² − 4 is negative on (−2, 1): area 12 − 3 = 9.

``check`` adds thin strips."""
PARAMS = {'k': -4}
ANSWER = 9
VARIANTS = [{'k': -5}]
TOL = 1e-4


def solve(k=-4):
    return -k * 3 - (2 ** 3 - (-1) ** 3) / 3


def check(k=-4):
    n = 30000
    return sum(abs((-2 + 3 * (i + 0.5) / n + 1) ** 2 + k) for i in range(n)) * 3 / n
