"""ข้อ 4 — A + B = 90°, so sin B = cos A = √(1 − 1/9) = 2√2/3.

The answer is sin B for sin A = p/q. ``check`` builds the triangle (a = p, c = q) and divides b by c."""

import math

PARAMS = {'p': 1, 'q': 3}
ANSWER = 2 * math.sqrt(2) / 3
VARIANTS = [{'p': 2}, {'p': 3, 'q': 5}, {'p': 5, 'q': 13}]


def solve(p=1, q=3):
    return math.cos(math.asin(p / q))


def check(p=1, q=3):
    b = math.sqrt(q * q - p * p)
    return b / q
