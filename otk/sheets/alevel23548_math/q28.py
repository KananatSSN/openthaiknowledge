"""ข้อ 28 — AB = 2b²/a and 2b = 5 · AB give a = 5b; 2a/AB = a²/b² = 25.

``check`` bisects for a with b = 1 and measures the chord; k is the given multiple."""
from math import sqrt

PARAMS = {'k': 5}
ANSWER = 25
VARIANTS = [{'k': 3}]


def solve(k=5):
    return k * k


def check(k=5):
    def chord(a):
        x = sqrt(a * a + 1)
        return 2 * sqrt(x * x / (a * a) - 1)
    lo, hi = 0.01, 1000.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if 2 / chord(a) < k else (lo, a)
    return round(2 * lo / chord(lo), 6)
