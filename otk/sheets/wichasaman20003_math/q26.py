"""ข้อ 26 — x + y = 127 − 94 = 33 with scores at most 20 forces both to be at least 13; sorted, the 5th and 6th scores are 12 and 13,
so the median is 12.5 whatever the split.

The answer is the median. ``solve`` reasons from the bound; ``check`` tries every split x + y."""

import statistics
from fractions import Fraction

PARAMS = {'known': (16, 8, 12, 13, 7, 9, 11, 18), 'mean': Fraction(127, 10), 'full': 20}
ANSWER = Fraction(25, 2)
VARIANTS = [{'mean': Fraction(13)}, {'known': (2, 3, 5, 9, 10, 11, 4, 6), 'mean': Fraction(87, 10)},
            {'known': (20, 19, 1, 2, 3, 15, 14, 16), 'mean': Fraction(63, 5)}]


def solve(known=PARAMS['known'], mean=Fraction(127, 10), full=20):
    s = mean * (len(known) + 2) - sum(known)
    low = s - full                                    # each unknown is at least s − full
    vals = sorted(list(known) + [low, s - low])
    n = len(vals)
    pair = vals[n // 2 - 1], vals[n // 2]
    # the median is fixed only if both unknowns sit above the middle pair whatever the split
    assert low >= pair[1]
    return Fraction(pair[0] + pair[1], 2)


def check(known=PARAMS['known'], mean=Fraction(127, 10), full=20):
    s = mean * (len(known) + 2) - sum(known)
    meds = {statistics.median(list(known) + [x, int(s) - x]) for x in range(0, full + 1) if 0 <= int(s) - x <= full}
    assert s == int(s)
    return Fraction(meds.pop()) if len(meds) == 1 else None
