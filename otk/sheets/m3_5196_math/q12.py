"""ข้อ 12 — mother 4c; (4c + 10) + (c + 10) ≤ 70 gives c ≤ 10 (option 2).

The answer is the child's greatest age for ratio k, years ahead y and total cap T. ``check`` tries c."""

from fractions import Fraction

PARAMS = {'k': 4, 'y': 10, 'T': 70}
ANSWER = 10
VARIANTS = [{'T': 80}, {'k': 3}, {'k': 5, 'y': 5, 'T': 100}]


def solve(k=4, y=10, T=70):
    import math
    return math.floor(Fraction(T - 2 * y, k + 1))


def check(k=4, y=10, T=70):
    return max(c for c in range(0, 1000) if (k * c + y) + (c + y) <= T)
