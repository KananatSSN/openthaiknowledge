"""ข้อ 2.8 — 12 scores averaging 75 total 900; the ten add to 705, so the other two add to 195 and differ by 3: 96 and 99. The sorted
middle pair is 75 and 83: median 79.

The answer is the median. ``check`` tries the two scores."""

from fractions import Fraction

PARAMS = {'known': (39, 46, 54, 60, 70, 75, 83, 86, 93, 99), 'mean': 75, 'diff': 3}
ANSWER = 79
VARIANTS = [{'diff': 5}, {'mean': 74}, {'known': (39, 46, 54, 60, 70, 75, 83, 86, 93, 90)}]


def solve(known=(39, 46, 54, 60, 70, 75, 83, 86, 93, 99), mean=75, diff=3):
    two = 12 * mean - sum(known)
    hi = Fraction(two + diff, 2)
    lo = hi - diff
    d = sorted([Fraction(x) for x in known] + [lo, hi])
    v = (d[5] + d[6]) / 2
    return int(v) if v.denominator == 1 else float(v)


def check(known=(39, 46, 54, 60, 70, 75, 83, 86, 93, 99), mean=75, diff=3):
    for lo2 in range(0, 400):
        lo = lo2 / 2
        hi = lo + diff
        if sum(known) + lo + hi == 12 * mean:
            d = sorted(list(known) + [lo, hi])
            v = (d[5] + d[6]) / 2
            return int(v) if v == int(v) else v
    return None
