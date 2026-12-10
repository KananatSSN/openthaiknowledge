"""ข้อ 18 — ten weights averaging 54 total 540; the eight known add to 450, so 2x = 90 and x = 45.

The answer is x. ``check`` tries every x."""

from fractions import Fraction

PARAMS = {'known': (45, 60, 60, 54, 57, 54, 65, 55), 'mean': 54}
ANSWER = 45
VARIANTS = [{'mean': 55}, {'mean': 50}, {'known': (45, 60, 60, 54, 57, 54, 65, 65)}]


def solve(known=(45, 60, 60, 54, 57, 54, 65, 55), mean=54):
    v = Fraction(mean * (len(known) + 2) - sum(known), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(known=(45, 60, 60, 54, 57, 54, 65, 55), mean=54):
    for x2 in range(0, 400):
        x = Fraction(x2, 2)
        if (sum(known) + 2 * x) / (len(known) + 2) == mean:
            return int(x) if x.denominator == 1 else float(x)
    return None
