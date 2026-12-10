"""ข้อ 9 — her age t in 2547 and 4t in 2559 give t = 4, so she was born in 2543 BE = 2000 CE.

The answer is the CE year of birth. ``check`` tries birth years."""

from fractions import Fraction

PARAMS = {'y1': 2547, 'y2': 2559, 'k': 4}
ANSWER = 2000
VARIANTS = [{'y2': 2556}, {'k': 3}, {'y1': 2550, 'y2': 2562}]


def solve(y1=2547, y2=2559, k=4):
    t = Fraction(y2 - y1, k - 1)
    v = y1 - t - 543
    return int(v) if v.denominator == 1 else float(v)


def check(y1=2547, y2=2559, k=4):
    for born in range(2400, 2600):
        if (y2 - born) == k * (y1 - born) and y1 - born >= 0:
            return born - 543
    return None
