"""ข้อ 11 — 4/5 of 500 cupcakes is 400, shared among 10 children: 40 each (option 1).

The answer is (a/b of the total) ÷ k. ``check`` deals the cupcakes out one round at a time."""

from fractions import Fraction

PARAMS = {'total': 500, 'a': 4, 'b': 5, 'k': 10}
ANSWER = 40
VARIANTS = [{'k': 8}, {'total': 600}, {'total': 300, 'a': 2, 'b': 3, 'k': 5}]


def solve(total=500, a=4, b=5, k=10):
    v = Fraction(total) * Fraction(a, b) / k
    return int(v) if v.denominator == 1 else float(v)


def check(total=500, a=4, b=5, k=10):
    pile = total // b * a
    each = 0
    while pile >= k:
        pile -= k
        each += 1
    return each
