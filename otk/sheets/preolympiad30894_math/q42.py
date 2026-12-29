"""ข้อ 42 — x³ + 2x² − 5x − 6 = (x + 1)(x − 2)(x + 3), printed in both ข and ค.

x²(x + 2) − (mx + c) with m = c − 1, which keeps −1 a root; the answer is the roots in order.
``check`` scans the integers."""
import math

PARAMS = {'m': 5, 'c': 6}
ANSWER = (-3, -1, 2)
VARIANTS = [{'m': 11, 'c': 12}, {'m': 19, 'c': 20}, {'m': 29, 'c': 30}]


def solve(m=5, c=6):
    # dividing by x + 1 leaves x² + x − c
    d = math.isqrt(1 + 4 * c)
    return tuple(sorted((-1, (-1 - d) // 2, (-1 + d) // 2)))


def check(m=5, c=6):
    return tuple(x for x in range(-60, 61) if x * x * (x + 2) - (m * x + c) == 0)
