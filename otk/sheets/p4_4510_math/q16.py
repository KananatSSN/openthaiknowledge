"""ข้อ 16 — 37, 111, 333, 999 multiplies by 3 each time (option 3).

The answer is the common multiplier. ``check`` tries multipliers."""

from fractions import Fraction

PARAMS = {'seq': [37, 111, 333, 999]}
ANSWER = 3
VARIANTS = [{'seq': [5, 20, 80, 320]}, {'seq': [12, 24, 48, 96]}, {'seq': [7, 35, 175, 875]}]


def solve(seq=[37, 111, 333, 999]):
    r = Fraction(seq[1], seq[0])
    assert all(Fraction(seq[j + 1], seq[j]) == r for j in range(len(seq) - 1))
    return int(r) if r.denominator == 1 else float(r)


def check(seq=[37, 111, 333, 999]):
    for k in range(2, 100):
        if all(seq[j] * k == seq[j + 1] for j in range(len(seq) - 1)):
            return k
    return None
