"""ข้อ 6 — 2πr = 3 · 4s gives r = 6s/π, so the circle's area is 36s²/π ≈ 11.5 times the square's: about 11.

The answer is the whole-number estimate. ``k`` is the perimeter multiple. ``check`` bisects r for the circumference."""

PARAMS = {'k': 3}
ANSWER = 11
VARIANTS = [{'k': 1}, {'k': 2}, {'k': 5}]


def solve(k=3):
    import math
    return round(4 * k * k / math.pi)


def check(k=3):
    import math
    lo, hi = 0.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 2 * math.pi * m < 4 * k else (lo, m)
    return round(math.pi * lo * lo)
