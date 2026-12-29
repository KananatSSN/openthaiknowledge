"""ข้อ 37 — Squaring: 2√((x − 16)(x − 11)) = 32 − x, so 3x² − 44x − 320 = 0: x = 20 (−16/3 is too small).

``check`` bisects."""
from math import sqrt

PARAMS = {'c': 5}                               # √(x + c)
ANSWER = 20
VARIANTS = [{'c': 14}]


def solve(c=5):
    # (2x − 27) + 2√… = x + c  →  4(x² − 27x + 176) = (27 + c − x)²
    k = 27 + c
    a, b, d = 3, 2 * k - 108, 704 - k * k
    return (-b + sqrt(b * b - 4 * a * d)) / (2 * a)


def check(c=5):
    lo, hi = 16.0, 200.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sqrt(m - 16) + sqrt(m - 11) < sqrt(m + c) else (lo, m)
    return lo
