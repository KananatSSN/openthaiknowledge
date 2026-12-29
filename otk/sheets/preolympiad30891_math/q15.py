"""ข้อ 15 — 0.787878… = 78/99.

``block`` is the repeating pair. ``check`` divides back and reads the digits."""
from fractions import Fraction

PARAMS = {'block': 78}
ANSWER = Fraction(78, 99)
VARIANTS = [{'block': 45}, {'block': 13}, {'block': 6}]


def solve(block=78):
    return Fraction(block, 99)


def check(block=78):
    target = int(f'{block:02d}' * 12)            # the first 24 decimals
    return next(Fraction(n, 99) for n in range(1, 99) if n * 10 ** 24 // 99 == target)
