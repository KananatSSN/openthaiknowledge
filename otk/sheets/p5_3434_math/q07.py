"""ข้อ 7 — 45 coins worth 113 baht: (113 − 45) ÷ (5 − 1) = 17 five-baht coins (option 1).

The answer is the number of five-baht coins. ``check`` tries every split."""

from fractions import Fraction

PARAMS = {'n': 45, 'total': 113}
ANSWER = 17
VARIANTS = [{'total': 121}, {'n': 41}, {'n': 30, 'total': 74}]


def solve(n=45, total=113):
    v = Fraction(total - n, 4)
    return int(v) if v.denominator == 1 else float(v)


def check(n=45, total=113):
    for f in range(n + 1):
        if f * 5 + (n - f) == total:
            return f
    return None
