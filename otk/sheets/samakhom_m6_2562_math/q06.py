"""ข้อ 6 — three digits with the sum 8: C(10, 2) = 45 numbers, so 0.045.

``s`` is the 8 (at most 9); for 1 the number 1000 comes too. ``check`` adds the digits of each number."""
from fractions import Fraction

PARAMS = {'s': 8}
ANSWER = Fraction(45, 1000)
VARIANTS = [{'s': 5}, {'s': 1}, {'s': 9}]


def solve(s):
    return Fraction((s + 2) * (s + 1) // 2 + (s == 1), 1000)


def check(s):
    return Fraction(sum(sum(map(int, str(n))) == s for n in range(1, 1001)), 1000)
