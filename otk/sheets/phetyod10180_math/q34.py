"""ข้อ 34 — The curves meet at (0, 0) and (3, 3); the area is 6 − 3 = 3.

``check`` adds strips in √x, which keeps the edge smooth."""
PARAMS = {'k': 3}
ANSWER = 3
VARIANTS = [{'k': 6}]
TOL = 1e-4


def solve(k=3):
    return k * k / 3


def check(k=3):
    n, total = 20000, 0
    for i in range(n):
        s = k ** 0.5 * (i + 0.5) / n
        x = s * s
        total += ((k * x) ** 0.5 - x * x / k) * 2 * s
    return total * k ** 0.5 / n
