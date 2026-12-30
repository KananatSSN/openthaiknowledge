"""ข้อ 15 — The price 2,400 falls to 1,680.

``check`` tries every percent; d is the loss 320."""
from fractions import Fraction

PARAMS = {'d': 320}
ANSWER = 30
VARIANTS = [{'d': 80}]


def solve(d=320):
    return 100 - Fraction(100 * (2000 - d), 2400)


def check(d=320):
    price = 2000 + 2000 * 20 // 100
    return next(p for p in range(101) if price * (100 - p) == 100 * (2000 - d))

