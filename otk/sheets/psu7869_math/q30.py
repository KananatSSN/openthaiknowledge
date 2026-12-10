"""ข้อ 30 — 2/3 − 1/6 − 1/4 = 1/4 of the pool is left after two days; taking a third leaves 1/6 = 20 litres, so 120 litres.

The answer is the capacity. ``check`` tries every whole capacity."""

from fractions import Fraction

PARAMS = {'start': (2, 3), 'day1': (1, 6), 'day2': (1, 4), 'left': 20}
ANSWER = 120
VARIANTS = [{'left': 30}, {'day2': (1, 3)}, {'start': (1, 1), 'day1': (1, 2), 'day2': (1, 4), 'left': 10}]


def solve(start=(2, 3), day1=(1, 6), day2=(1, 4), left=20):
    rest = Fraction(*start) - Fraction(*day1) - Fraction(*day2)
    v = left / (rest * Fraction(2, 3))
    return int(v) if v.denominator == 1 else float(v)


def check(start=(2, 3), day1=(1, 6), day2=(1, 4), left=20):
    for c in range(1, 100000):
        w = Fraction(c) * Fraction(*start) - c * Fraction(*day1) - c * Fraction(*day2)
        w -= w / 3
        if w == left:
            return c
    return None
