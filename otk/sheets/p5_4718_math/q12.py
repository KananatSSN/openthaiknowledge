"""ข้อ 12 — 4/5 of 300 packets is 240, shared among 6 children: 40 each (option 4).

The answer is (a/b of the total) ÷ k. ``check`` deals the packets out one round at a time."""

from fractions import Fraction

PARAMS = {'total': 300, 'a': 4, 'b': 5, 'k': 6}
ANSWER = 40
VARIANTS = [{'k': 8}, {'total': 450}, {'total': 240, 'a': 2, 'b': 3, 'k': 5}]


def solve(total=300, a=4, b=5, k=6):
    v = Fraction(total) * Fraction(a, b) / k
    return int(v) if v.denominator == 1 else float(v)


def check(total=300, a=4, b=5, k=6):
    pile = total // b * a
    each = 0
    while pile >= k:
        pile -= k
        each += 1
    return each
