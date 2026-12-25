"""ข้อ 24 — both sides hold ab + bc + ca: over bc on the left and over ac, times 10, on the right. So a = 10b and 12b + 3c ≤ 50: 12 + 8 + 4 =
24 triples.

10 is ``k`` and 50 ``top``. ``check`` tries every triple."""
from fractions import Fraction

PARAMS = {'k': 10, 'top': 50}
ANSWER = 24
VARIANTS = [{'k': 2}, {'top': 30}, {'k': 5, 'top': 40}]


def solve(k, top):
    return sum((top - (k + 2) * b) // 3 for b in range(1, top // (k + 2) + 1))


def check(k, top):
    count = 0
    for a in range(1, top):
        for b in range(1, (top - a) // 2 + 1):
            for c in range(1, (top - a - 2 * b) // 3 + 1):
                count += Fraction(a, b) + Fraction(a, c) + 1 == k * (Fraction(b, c) + Fraction(b, a) + 1)
    return count
