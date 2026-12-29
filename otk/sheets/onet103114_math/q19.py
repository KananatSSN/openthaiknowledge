"""ข้อ 19 — x² + (x + 2)² = (x + 3)² gives x² − 2x − 5 = 0, x = 1 + √6, and the perimeter is 3x + 5 = 8 + 3√6.

``check`` halves an interval for x."""
import math

PARAMS = {'a': 2, 'b': 3}
ANSWER = 8 + 3 * math.sqrt(6)
VARIANTS = [{'b': 4}, {'a': 1}, {'a': 7, 'b': 8}]


def solve(a=2, b=3):
    x = (b - a) + math.sqrt((b - a) ** 2 + b * b - a * a)
    return 3 * x + a + b


def check(a=2, b=3):
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x * x + (x + a) ** 2 < (x + b) ** 2 else (lo, x)
    return lo + (lo + a) + (lo + b)
