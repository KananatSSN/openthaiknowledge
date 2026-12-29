"""ข้อ 15 — The top is 180/3 = 60 m above the centre; x² = 2500(1 + 60²/6400) = 62.5².

``check`` bisects the printed equation for x."""
from math import sqrt

PARAMS = {'height': 180}
ANSWER = 125
VARIANTS = [{'height': 240}]


def solve(height=180):
    return 2 * 50 * sqrt(1 + (height / 3 / 80) ** 2)


def check(height=180):
    y, lo, hi = height / 3, 0.0, 1000.0
    assert abs(2 * y + y - height) < 1e-9       # the bottom is twice as far as the top
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 64 * x * x - 25 * y * y < 160000 else (lo, x)
    return 2 * lo
