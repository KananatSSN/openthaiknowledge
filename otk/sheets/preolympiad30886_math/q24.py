"""ข้อ 24 — 0.153153… = 153/999 = 17/111, so A = 17 and 2A = 34.

``block`` repeats. ``check`` reads the first decimals of A/111."""
from fractions import Fraction

PARAMS = {'block': 153}
ANSWER = 34
VARIANTS = [{'block': 252}, {'block': 459}, {'block': 27}]


def solve(block=153):
    return 2 * 111 * Fraction(block, 999)


def check(block=153):
    digits = int(f'{block:03d}' * 8)
    return next(2 * A for A in range(1, 111) if A * 10 ** 24 // 111 == digits)
