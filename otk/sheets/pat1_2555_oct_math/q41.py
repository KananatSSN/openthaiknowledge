"""ข้อ 41 — for each gap d from 1 to 7 there are k − d pairs: 7k − 28 = 714, k = 106.

7 is ``g`` and 714 ``n``. ``check`` adds the pairs that each new number brings."""
from fractions import Fraction

PARAMS = {'g': 7, 'n': 714}
ANSWER = 106
VARIANTS = [{'g': 3, 'n': 54}, {'n': 77}, {'g': 1, 'n': 9}]


def solve(g, n):
    return Fraction(n + g * (g + 1) // 2, g)


def check(g, n):
    total = 0
    for k in range(1, 5000):
        total += sum(1 for a in range(max(1, k - g), k))
        if total == n:
            return k
    return None
