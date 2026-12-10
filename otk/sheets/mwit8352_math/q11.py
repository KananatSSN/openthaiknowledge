"""ข้อ 11 — (√p + √q + √r)(√p − √q − √r)(√p + √q − √r)(√p − √q + √r) = (p − q − r)² − 4qr; for 7, 8, 9: 100 − 288 = −188, |A|/2 = 94.

The answer is |A|/2. ``check`` multiplies the four factors numerically.
"""

import math

PARAMS = {"p": 7, "q": 8, "r": 9}
ANSWER = 94.0
VARIANTS = [{"p": 2, "q": 3, "r": 5}, {"p": 10}, {"p": 1, "q": 1, "r": 1}]
TOL = 1e-9


def solve(p=7, q=8, r=9):
    return abs((p - q - r) ** 2 - 4 * q * r) / 2


def check(p=7, q=8, r=9):
    a, b, c = math.sqrt(p), math.sqrt(q), math.sqrt(r)
    return abs((a + b + c) * (a - b - c) * (a + b - c) * (a - b + c)) / 2
