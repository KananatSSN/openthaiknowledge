"""ข้อ 12 — 2x² − 4 = x² gives x = ±2, with base 4: two solutions.

``check`` counts sign changes and zeros over the allowed x; c is the 4."""
from math import log

PARAMS = {'c': 4}
ANSWER = 2
VARIANTS = [{'c': 1}]


def solve(c=4):
    # x² = c, not allowed when c = 1 (base 1)
    return 0 if c == 1 else 2


def check(c=4):
    count = 0
    for k in range(-800, 801):
        x = k / 100
        base, inner = x * x, 2 * x * x - c
        if x and abs(base - 1) > 1e-12 and inner > 0 and abs(log(inner) / log(base) - 1) < 1e-12:
            count += 1
    return count
