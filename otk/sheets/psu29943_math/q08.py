"""ข้อ 8 — coffee sweets: 4 + 14 + 12 = 30 of 100; adding w makes 75%: (30 + w)/(100 + w) = 3/4, w = 180.

The answer is w. ``check`` adds sweets one at a time."""

from fractions import Fraction

PARAMS = {'boxes': ((40, 10), (28, 50), (32, Fraction(75, 2))), 'target': 75}
ANSWER = 180
VARIANTS = [{'target': 50}, {'target': 60}, {'boxes': ((40, 10), (28, 50), (32, 25))}]


def solve(boxes=((40, 10), (28, 50), (32, Fraction(75, 2))), target=75):
    n = sum(c for c, _ in boxes)
    k = sum(Fraction(c) * p / 100 for c, p in boxes)
    w = (Fraction(target, 100) * n - k) / (1 - Fraction(target, 100))
    return int(w) if w.denominator == 1 else float(w)


def check(boxes=((40, 10), (28, 50), (32, Fraction(75, 2))), target=75):
    n = sum(c for c, _ in boxes)
    k = sum(Fraction(c) * p / 100 for c, p in boxes)
    w = 0
    while (k + w) * 100 < target * (n + w):
        w += 1
    return w if (k + w) * 100 == target * (n + w) else None
