"""ข้อ 1.11 — k(1 + 1/k) = k + 1, so after the leading 1 the terms are 3, 4, …, 124: 1 + (3 + … + 124) = 7748.

The answer is the sum. ``check`` adds the printed terms exactly."""

from fractions import Fraction

PARAMS = {'n': 123}
ANSWER = 7748
VARIANTS = [{'n': 10}, {'n': 50}, {'n': 200}]


def solve(n=123):
    return 1 + (n + 1) * (n + 2) // 2 - 3


def check(n=123):
    v = 1 + sum(k * (1 + Fraction(1, k)) for k in range(2, n + 1))
    return int(v)
