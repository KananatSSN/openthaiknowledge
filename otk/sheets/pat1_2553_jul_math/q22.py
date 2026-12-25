"""ข้อ 22 — 6 results have the sum 7 and 4 the product 12, with (3, 4) and (4, 3) in both: 8/36 = 2/9.

``s`` and ``p`` are the 7 and 12. ``check`` lists the results."""
from fractions import Fraction

PARAMS = {'s': 7, 'p': 12}
ANSWER = Fraction(2, 9)
VARIANTS = [{'p': 6}, {'s': 8}, {'s': 4, 'p': 25}]


def solve(s, p):
    count = 0
    for a in range(1, 7):
        second = {s - a} | ({p // a} if p % a == 0 else set())
        count += sum(1 <= b <= 6 for b in second)
    return Fraction(count, 36)


def check(s, p):
    return Fraction(sum(a + b == s or a * b == p for a in range(1, 7) for b in range(1, 7)), 36)
