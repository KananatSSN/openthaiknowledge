"""ข้อ 2.10 — the mean 16 gives 82 + 2a = 112, so a = 15 and the sorted data 13, 14, 15, 15, 16, 18, 21 have median 15.

The answer is the median for the known values and mean M. ``check`` tries a."""

from fractions import Fraction

PARAMS = {'known': (16, 13, 18, 14, 21), 'M': 16}
ANSWER = 15
VARIANTS = [{'M': 17}, {'known': (10, 13, 18, 14, 21)}, {'known': (16, 13, 18, 14, 30), 'M': 18}]


def solve(known=(16, 13, 18, 14, 21), M=16):
    a = Fraction(7 * M - sum(known), 2)
    d = sorted([*known, a, a])
    v = Fraction(d[3])
    return int(v) if v.denominator == 1 else float(v)


def check(known=(16, 13, 18, 14, 21), M=16):
    for a2 in range(-1000, 1001):
        a = a2 / 2
        if abs((sum(known) + 2 * a) / 7 - M) < 1e-12:
            d = sorted([*known, a, a])
            v = d[3]
            return int(v) if v == int(v) else v
    return None
