"""ข้อ 2.9 — the Viking ship seats 6 a lock, so 72 riders fill 12 locks.

The answer is the locks. The bar is read as 6. ``check`` seats riders lock by lock."""

from fractions import Fraction

PARAMS = {'per': 6, 'total': 72}
ANSWER = 12
VARIANTS = [{'total': 90}, {'per': 4}, {'per': 12, 'total': 144}]


def solve(per=6, total=72):
    v = Fraction(total, per)
    return int(v) if v.denominator == 1 else float(v)


def check(per=6, total=72):
    locks, seated = 0, 0
    while seated < total:
        locks += 1
        seated += per
    return locks
