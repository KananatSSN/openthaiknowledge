"""ข้อ 2 — 35% of 800 pomelos are ขาวน้ำผึ้ง, so the other 65% are 520 (option 4). The answer is the rest after taking p% away.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 800, 'p': 35}
ANSWER = 520
VARIANTS = [{'p': 45}, {'base': 600}, {'base': 1200, 'p': 15}]


def solve(base=800, p=35):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=800, p=35):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
