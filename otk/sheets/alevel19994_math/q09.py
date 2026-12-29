"""ข้อ 9 — The first piece covers [2, 47] and the second [40, 70), together [2, 70).

TCAS gave free marks for this item, although as printed option 4 is the range.
The answer is the pair of ends (the upper one is not reached). ``check`` samples the function."""
from fractions import Fraction

PARAMS = {'cut': 15, 'end': 30}
ANSWER = (2, 70)
VARIANTS = [{'cut': 14}, {'cut': 10, 'end': 35}, {'cut': 18, 'end': 25}]


def solve(cut=15, end=30):
    left, right = (2, 3 * cut + 2), (100 - 2 * end, 100 - 2 * cut)
    assert right[0] <= left[1] < right[1]        # the pieces overlap
    return (min(left[0], right[0]), right[1])


def check(cut=15, end=30):
    y = sorted(3 * x + 2 if x <= cut else 100 - 2 * x for x in (Fraction(k, 100) for k in range(100 * end + 1)))
    step = Fraction(3, 100)
    assert all(b - a <= step for a, b in zip(y, y[1:]))        # no gap
    top = 100 - 2 * cut
    assert y[-1] < top <= y[-1] + step
    return (y[0], top)
