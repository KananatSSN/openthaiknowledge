"""ข้อ 7 — 68 ÷ 2 − 12 = 22 m (option 3).

The answer is the length. ``check`` tries lengths."""

from fractions import Fraction

PARAMS = {'P': 68, 'w': 12}
ANSWER = 22
VARIANTS = [{'P': 80}, {'w': 15}, {'P': 50, 'w': 9}]


def solve(P=68, w=12):
    v = Fraction(P, 2) - w
    return int(v) if v.denominator == 1 else float(v)


def check(P=68, w=12):
    for L in range(0, 100000):
        if 2 * (L + w) == P:
            return L
    return None
