"""ข้อ 3 — 15 values sum to 105; with five equal values v the mean is 6: 105 + 5v = 120, v = 3.

The answer is v. ``check`` tries every v."""

from fractions import Fraction

PARAMS = {'mean': 7, 'total': 105, 'add': 5, 'new': 6}
ANSWER = 3
VARIANTS = [{'new': 5}, {'add': 3, 'new': Fraction(13, 2)}, {'total': 70}]


def solve(mean=7, total=105, add=5, new=6):
    n = Fraction(total, mean)
    v = (new * (n + add) - total) / add
    return int(v) if v.denominator == 1 else float(v)


def check(mean=7, total=105, add=5, new=6):
    n = total // mean
    for k in range(-400, 401):
        v = Fraction(k, 4)
        if Fraction(total + add * v, n + add) == new:
            return int(v) if v.denominator == 1 else float(v)
    return None
