"""ข้อ 18 — Khem 24,400 g, Keng 72,500 − 24,400 − 22,800 = 25,300 g.

``check`` tries the weights; k is Khamron's weight in grams."""
PARAMS = {'k': 22800}
ANSWER = 900
VARIANTS = [{'k': 22500}]


def solve(k=22800):
    khem = k + 1600
    keng = 72500 - k - khem
    return abs(keng - khem)


def check(k=22800):
    keng = next(v for v in range(0, 72500, 100) if v + (k + 1600) + k == 72500)
    return max(keng, k + 1600) - min(keng, k + 1600)

