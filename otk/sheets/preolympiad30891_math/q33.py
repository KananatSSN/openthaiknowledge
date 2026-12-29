"""ข้อ 33 — (2x − 3)² = 4x² − 12x + 9; the answer is the coefficients (x², x, constant).

(px + q)². ``check`` interpolates from three values."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': -3}
ANSWER = (4, -12, 9)
VARIANTS = [{'q': 5}, {'p': 7, 'q': 1}, {'p': -3, 'q': -4}]


def solve(p=2, q=-3):
    return (p * p, 2 * p * q, q * q)


def check(p=2, q=-3):
    lo, mid, hi = (Fraction((p * x + q) ** 2) for x in (-1, 0, 1))
    return ((hi + lo) / 2 - mid, (hi - lo) / 2, mid)
