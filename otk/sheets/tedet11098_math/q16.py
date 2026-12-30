"""ข้อ 16 — The numbers are 10, 14 and 6 and the prices 9k, 8k and 15k.

``check`` tries the prices; m is the 1,168 baht."""
from fractions import Fraction

PARAMS = {'m': 1168}
ANSWER = 128
VARIANTS = [{'m': 1460}]


def solve(m=1168):
    return 32 * Fraction(m, 292)


def check(m=1168):
    k = next(k for k in range(1, 50) if 5 * k + 7 * k + 3 * k == 30)
    for red in range(9, 900, 9):
        blue, yellow = red // 9 * 8, red // 9 * 15
        if 5 * k * red + 7 * k * blue + 3 * k * yellow == m:
            return red + blue + yellow
    return None

