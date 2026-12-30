"""ข้อ 23 — 4 − (9 − x²) > 0 and x² ≤ 9 give [−3, −√5) ∪ (√5, 3]: 9 + 5 + 5 + 9 = 28.

``check`` finds the ends on a fine net of squares; c is the 4."""
from math import sqrt

PARAMS = {'c': 4}
ANSWER = 28
VARIANTS = [{'c': 5}]


def solve(c=4):
    return 2 * 9 + 2 * (9 - c)


def check(c=4):
    # the domain depends on x² = s only
    s = [k / 1000 for k in range(0, 20001)]
    inside = [v for v in s if v <= 9 and c - sqrt(9 - v) ** 2 > 1e-9]
    return round(2 * (max(inside) + min(inside)), 1)
