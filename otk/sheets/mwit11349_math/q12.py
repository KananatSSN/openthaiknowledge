"""ข้อ 12 — data 8, 9, 11, m, 13, 15, 3m with mean 12: 56 + 4m = 84, m = 7; sorted 7, 8, 9, 11, 13, 15, 21, median 11.

The answer is the median. ``check`` tries whole m from 0 to 100.
"""

from fractions import Fraction

PARAMS = {"mean": 12}
ANSWER = 11
VARIANTS = [{"mean": 10}, {"mean": 16}, {"mean": 20}]


def solve(mean=12):
    m = Fraction(7 * mean - 56, 4)
    data = sorted([8, 9, 11, m, 13, 15, 3 * m])
    return float(data[3]) if data[3].denominator != 1 else int(data[3])


def check(mean=12):
    for m in [Fraction(k, 4) for k in range(0, 401)]:
        data = [8, 9, 11, m, 13, 15, 3 * m]
        if sum(data) == 7 * mean:
            med = sorted(data)[3]
            return float(med) if med.denominator != 1 else int(med)
    return None
