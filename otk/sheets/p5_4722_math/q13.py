"""ข้อ 13 — a profit of 1,380 − 1,100 = 280 on 1,100 is (280/1,100) × 100 = 280/11 ≈ 25.45% (option 4). The answer is the value of that expression. A value that is not a whole number is recorded as (numerator, denominator) in lowest terms. ``check`` reduces (sale − cost)·100 / cost by the greatest common factor."""

from fractions import Fraction

PARAMS = {'cost': 1100, 'sale': 1380}
ANSWER = (280, 11)
VARIANTS = [{'sale': 1375}, {'cost': 1200}, {'cost': 900, 'sale': 1170}]


def solve(cost=1100, sale=1380):
    v = Fraction((sale - cost) * 100, cost)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(cost=1100, sale=1380):
    top = (sale - cost) * 100
    g = max(d for d in range(1, cost + 1) if top % d == 0 and cost % d == 0)
    return (top // g, cost // g) if cost // g != 1 else top // g
