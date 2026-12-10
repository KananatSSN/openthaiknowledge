"""ข้อ 12 — a 76 cm loop makes a 19 × 19 square (361) or a 16 × 22 rectangle (352): 9 apart.

The answer is the difference. ``check`` tries rectangle widths."""

from fractions import Fraction

PARAMS = {'rope': 76, 'more': 6}
ANSWER = 9
VARIANTS = [{'more': 4}, {'rope': 100}, {'rope': 60, 'more': 10}]


def solve(rope=76, more=6):
    s = Fraction(rope, 4)
    w = Fraction(rope, 2) - more
    w /= 2
    v = s * s - w * (w + more)
    return int(v) if v.denominator == 1 else float(v)


def check(rope=76, more=6):
    for i in range(1, 4 * rope):
        w = Fraction(i, 4)
        if 2 * (w + w + more) == rope:
            v = Fraction(rope, 4) ** 2 - w * (w + more)
            return int(v) if v.denominator == 1 else float(v)
    return None
