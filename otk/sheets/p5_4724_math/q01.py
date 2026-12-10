"""ข้อ 1 — using 1/8 of the 30 kg each time, the flour lasts 8 times (option 2).

The answer is how many times a/b of the total can be taken. ``check`` takes the share away until nothing is left."""

from fractions import Fraction

PARAMS = {'total': 30, 'a': 1, 'b': 8}
ANSWER = 8
VARIANTS = [{'b': 6}, {'total': 45}, {'total': 20, 'a': 1, 'b': 5}]


def solve(total=30, a=1, b=8):
    v = Fraction(total) / (Fraction(total) * Fraction(a, b))
    return int(v) if v.denominator == 1 else float(v)


def check(total=30, a=1, b=8):
    left, share, k = Fraction(total), Fraction(total * a, b), 0
    while left >= share:
        left -= share
        k += 1
    return k
