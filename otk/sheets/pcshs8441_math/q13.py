"""ข้อ 13 — rows of 7: A = C − 7, B = C − 1, D = C + 1, so the frame sums to 4C − 7 = 2025 and C = 508.

The answer is C. ``check`` slides the frame over the grid."""

from fractions import Fraction

PARAMS = {'total': 2025, 'w': 7}
ANSWER = 508
VARIANTS = [{'total': 1993}, {'w': 9, 'total': 2021}, {'total': 993}]


def solve(total=2025, w=7):
    v = Fraction(total + w, 4)
    return int(v) if v.denominator == 1 else None


def check(total=2025, w=7):
    for C in range(1, 10 ** 5):
        col = (C - 1) % w
        if 0 < col < w - 1 and C > w and (C - w) + (C - 1) + C + (C + 1) == total:
            return C
    return None
