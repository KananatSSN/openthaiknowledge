"""ข้อ 40 — 12 like both, so 108 like one subject only, and 4/9 of them is 48.

This takes it that every student likes at least one subject, which the paper does not say.
``check`` tries numbers of students."""
from fractions import Fraction

PARAMS = {'total': 120, 'percent': 10, 'p': 4, 'q': 5}
ANSWER = 48
VARIANTS = [{'total': 200}, {'percent': 25}, {'p': 7, 'q': 5}]


def solve(total=120, percent=10, p=4, q=5):
    return Fraction(total * (100 - percent) * p, 100 * (p + q))


def check(total=120, percent=10, p=4, q=5):
    both = total * percent // 100
    return next(m for m in range(total + 1) if m * q == p * (total - both - m))
