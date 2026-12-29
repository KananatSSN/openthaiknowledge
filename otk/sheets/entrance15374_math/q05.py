"""ข้อ 5 — x̄ = 3, s² = 340/10 − 9 = 25, so x₅ = 3 + 0.4 × 5 = 5.

``check`` builds ten numbers with these sums and undoes the standard score."""
from math import sqrt

PARAMS = {'total': 30, 'squares': 340, 'z': 0.4, 'n': 10}
ANSWER = 5
VARIANTS = [{'z': -1}, {'total': 40, 'squares': 520}]


def solve(total=30, squares=340, z=0.4, n=10):
    m = total / n
    return m + z * sqrt(squares / n - m * m)


def check(total=30, squares=340, z=0.4, n=10):
    m = total / n
    d = sqrt((squares - n * m * m) / 2)
    data = [m] * (n - 2) + [m - d, m + d]
    assert abs(sum(data) - total) < 1e-9 and abs(sum(x * x for x in data) - squares) < 1e-6
    mean = sum(data) / n
    s = sqrt(sum((x - mean) ** 2 for x in data) / n)
    lo, hi = -100.0, 100.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (x - mean) / s < z else (lo, x)
    return lo
