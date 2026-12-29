"""ข้อ 21 — P = (x² − 2x + 4)(x − r) and P(2) = 4(2 − r) = 5.

``check`` multiplies out with the two complex roots."""
from fractions import Fraction as F

PARAMS = {'rem': 5}
ANSWER = 0.75
VARIANTS = [{'rem': 3}, {'rem': 6}]


def solve(rem=5):
    return 2 - F(rem, 4)


def check(rem=5):
    w = complex(1, 3 ** 0.5)
    return next(k / 60 for k in range(-600, 601) if abs((2 - w) * (2 - w.conjugate()) * (2 - k / 60) - rem) < 1e-9)
