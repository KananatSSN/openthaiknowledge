"""ข้อ 29 — white over and white back: ⅔·½; black over and black back: ⅓·¾. Together 7/12.

``one`` and ``two`` are the baskets as (white, black). ``check`` lists the draws."""
from fractions import Fraction

PARAMS = {'one': (2, 1), 'two': (1, 2)}
ANSWER = Fraction(7, 12)
VARIANTS = [{'one': (3, 3)}, {'two': (4, 1)}, {'one': (1, 4), 'two': (2, 2)}]


def solve(one, two):
    return sum(Fraction(one[c], sum(one)) * Fraction(two[c] + 1, sum(two) + 1) for c in (0, 1))


def check(one, two):
    first, second = 'W' * one[0] + 'B' * one[1], 'W' * two[0] + 'B' * two[1]
    draws = [(x, y) for x in first for y in second + x]
    return Fraction(sum(x == y for x, y in draws), len(draws))
