"""ข้อ 29 — Σ(x − 4)² = Σ(x − 6)² + 5 · 2² leaves 10 for the squares about the mean: s = √(10/5).

s divides by n. ``check`` builds five numbers that fit."""
from math import sqrt

PARAMS = {'mean': 6, 'about': 4, 'total': 30, 'n': 5}
ANSWER = 1.4142135623730951
VARIANTS = [{'total': 40}, {'about': 5}]


def solve(mean=6, about=4, total=30, n=5):
    return sqrt(total / n - (mean - about) ** 2)


def check(mean=6, about=4, total=30, n=5):
    lo, hi = 0.0, 100.0                 # mean ± e and the rest at the mean
    for _ in range(100):
        e = (lo + hi) / 2
        data = [mean - e, mean + e] + [mean] * (n - 2)
        lo, hi = (e, hi) if sum((x - about) ** 2 for x in data) < total else (lo, e)
    return sqrt(sum(x * x for x in data) / n - (sum(data) / n) ** 2)
