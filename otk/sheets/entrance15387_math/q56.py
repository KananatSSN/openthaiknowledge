"""ข้อ 56 — the median is the mean, 3 ÷ ¼.

``check`` tries whole means."""
from fractions import Fraction as F

PARAMS = {'cv': F(1, 4), 's': 3}
ANSWER = 12
VARIANTS = [{'s': 5}, {'cv': F(1, 5)}]


def solve(cv=F(1, 4), s=3):
    return s / cv


def check(cv=F(1, 4), s=3):
    return next(m for m in range(1, 500) if F(s, m) == cv)
