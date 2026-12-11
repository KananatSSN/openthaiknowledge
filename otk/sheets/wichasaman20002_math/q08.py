"""ข้อ 8 — more than 2 dogs: 0.10 + 0.05 = 0.15.

The answer is P(more than k dogs). ``check`` uses the complement."""

from fractions import Fraction as F

PARAMS = {'rel': (F(3, 10), F(3, 10), F(1, 4), F(1, 10), F(1, 20)), 'k': 2}
ANSWER = F(3, 20)
VARIANTS = [{'k': 0}, {'k': 3}, {'rel': (F(1, 5), F(1, 5), F(1, 5), F(1, 5), F(1, 5)), 'k': 1}]


def solve(rel=PARAMS['rel'], k=2):
    return sum(rel[k + 1:])


def check(rel=PARAMS['rel'], k=2):
    return 1 - sum(p for i, p in enumerate(rel) if i <= k)
