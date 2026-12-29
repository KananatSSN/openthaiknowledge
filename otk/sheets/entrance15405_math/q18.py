"""ข้อ 18 — Costs rose by 1.8, so the old standard needs 2500 · 1.8 = 4500 baht, more than 4000.

``check`` compares the share of the pay that goes to living costs."""
from fractions import Fraction as F

PARAMS = {'pay': 4000}
ANSWER = '1'
VARIANTS = [{'pay': 4500}, {'pay': 5000}]


def solve(pay=4000):
    need = 2500 * 2700 / 1500
    return '1' if need > pay else '2' if need < pay else '3'


def check(pay=4000):
    before, now = F(1500, 2500), F(2700, pay)
    return '1' if now > before else '2' if now < before else '3'
