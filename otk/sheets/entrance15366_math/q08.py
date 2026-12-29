"""ข้อ 8 — the 2543 total is 0.8 of 2542's and 1.2 of 2541's, so 2542's is 1.5 times 2541's.

``check`` sets the 2543 total to a convenient number."""
from fractions import Fraction as F

PARAMS = {'on42': 80, 'on41': 120}
ANSWER = 50
VARIANTS = [{'on41': 100}, {'on42': 75}]


def solve(on42=80, on41=120):
    return 100 * F(on41, on42) - 100


def check(on42=80, on41=120):
    last = on42 * on41
    p42 = next(p for p in range(1, 10 ** 6) if p * on42 == 100 * last)
    p41 = next(p for p in range(1, 10 ** 6) if p * on41 == 100 * last)
    return F(100 * (p42 - p41), p41)
