"""ข้อ 11 — s = 10√(1.35 − 0.15²) = 11.52.

``check`` uses the midpoints."""
from math import sqrt

PARAMS = {'f': (15, 20, 40, 15, 10)}
ANSWER = 10 * sqrt(1.3275)
VARIANTS = [{'f': (10, 20, 40, 20, 10)}]


def solve(f=(15, 20, 40, 15, 10)):
    n, d = sum(f), (-2, -1, 0, 1, 2)
    return 10 * sqrt(sum(a * a * b for a, b in zip(d, f)) / n - (sum(a * b for a, b in zip(d, f)) / n) ** 2)


def check(f=(15, 20, 40, 15, 10)):
    x = [504.5 + 10 * k for k, n in enumerate(f) for _ in range(n)]
    m = sum(x) / len(x)
    return sqrt(sum((v - m) ** 2 for v in x) / len(x))
