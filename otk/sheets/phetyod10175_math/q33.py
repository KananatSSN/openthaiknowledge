"""ข้อ 33 — y = (x + 1)² − 4 is below the axis: 8 − 8/3 = 16/3.

``check`` adds thin strips."""
PARAMS = {'k': -4}
ANSWER = 16 / 3
VARIANTS = [{'k': -5}]
TOL = 1e-4


def solve(k=-4):
    return -2 * k - 8 / 3


def check(k=-4):
    n = 20000
    return sum(abs((2 * (i + 0.5) / n) ** 2 + k) for i in range(n)) * 2 / n
