"""ข้อ 2 — leaving 2 for every pile size from 12 to 15 means 2 more than ค.ร.น.(12, 13, 14, 15) = 5460: 5462 mangosteens for 16,386 baht,
3 baht each.

The answer is the price each. ``check`` searches the count."""

from fractions import Fraction

PARAMS = {'cost': 16386, 'lo': 12, 'hi': 15, 'r': 2}
ANSWER = 3
VARIANTS = [{'cost': 21848}, {'r': 6, 'cost': 16398}, {'lo': 10, 'hi': 12, 'cost': 1323}]


def solve(cost=16386, lo=12, hi=15, r=2):
    import math
    n = math.lcm(*range(lo, hi + 1)) + r
    v = Fraction(cost, n)
    return int(v) if v.denominator == 1 else float(v)


def check(cost=16386, lo=12, hi=15, r=2):
    n = next(n for n in range(r + 1, 10 ** 6) if all(n % k == r for k in range(lo, hi + 1)))
    v = cost / n
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
