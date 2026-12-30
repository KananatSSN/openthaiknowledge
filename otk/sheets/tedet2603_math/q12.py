"""ข้อ 12 — 2πr³ : (2/3)πr³ = 3.

``check`` adds thin slices of the hemisphere; k is the height divided by the diameter."""
PARAMS = {'k': 1}
ANSWER = 3
VARIANTS = [{'k': 2}]


def solve(k=1):
    return 3 * k


def check(k=1):
    n = 1000
    half = sum(1 - ((i + 0.5) / n) ** 2 for i in range(n)) / n
    return round(2 * k / half, 4)

