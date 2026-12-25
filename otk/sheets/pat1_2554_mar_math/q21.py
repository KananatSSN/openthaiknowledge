"""ข้อ 21 — 144 of the 1024 results have no two heads together (a Fibonacci number): 880/1024 = 55/64.

10 is ``n``. ``check`` lists all results."""
from fractions import Fraction

PARAMS = {'n': 10}
ANSWER = Fraction(55, 64)
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 12}]


def solve(n):
    tail, head = 1, 0                                     # results with no HH, by the last throw
    for _ in range(n):
        tail, head = tail + head, tail
    return 1 - Fraction(tail + head, 2 ** n)


def check(n):
    return Fraction(sum(m & (m >> 1) != 0 for m in range(2 ** n)), 2 ** n)
