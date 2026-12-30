"""ข้อ 20 — 10! has two factors 5 and 50! has twelve, so the sum has exactly two: k = 2.

``check`` counts the zeros at the end of the number; n is the 10."""
from math import factorial

PARAMS = {'n': 10}
ANSWER = 2
VARIANTS = [{'n': 20}]


def solve(n=10):
    def power(m, p):
        return m // p + (power(m // p, p) if m >= p else 0)
    five, two = min(power(n, 5), power(50, 5)), min(power(n, 2), power(50, 2))
    assert power(n, 5) < power(50, 5) and two > five
    return five


def check(n=10):
    v, k = factorial(n) + factorial(50), 0
    while v % 10 == 0:
        v, k = v // 10, k + 1
    return k

