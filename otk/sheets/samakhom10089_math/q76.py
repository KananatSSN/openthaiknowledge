"""ข้อ 76 — y² = 16/x² + x²/4, so f(√8) = 2 and f(2) = f(4) = √5: 2 + 5 = 7.

``check`` finds y from Heron's formula by bisection; S is the area."""
from math import sqrt

PARAMS = {'S': 2}
ANSWER = 7
VARIANTS = [{'S': 4}]


def solve(S=2):
    def f(x):
        return sqrt(4 * S * S / (x * x) + x * x / 4)
    return f(sqrt(8)) + f(2) * f(4)


def check(S=2):
    def f(x):
        lo, hi = x / 2, 100.0
        for _ in range(100):
            y = (lo + hi) / 2
            p = (x + 2 * y) / 2
            lo, hi = (y, hi) if p * (p - x) * (p - y) ** 2 < S * S else (lo, y)
        return lo
    return round(f(sqrt(8)) + f(2) * f(4), 9)
