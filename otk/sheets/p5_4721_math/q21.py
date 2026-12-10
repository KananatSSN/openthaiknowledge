"""ข้อ 21 — of 140 villagers, 45% (63) are farmers and 25% (35) orchard growers: 28 more farmers.

The answer is p% − q% of the total. ``check`` works out both groups and subtracts."""

from fractions import Fraction

PARAMS = {'total': 140, 'p': 45, 'q': 25}
ANSWER = 28
VARIANTS = [{'total': 260}, {'p': 50, 'q': 15}, {'total': 400, 'p': 35, 'q': 20}]


def solve(total=140, p=45, q=25):
    v = Fraction(total * (p - q), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(total=140, p=45, q=25):
    a = sum(Fraction(total, 100) for _ in range(p))
    b = sum(Fraction(total, 100) for _ in range(q))
    v = Fraction(a - b)
    return int(v) if v.denominator == 1 else float(v)
