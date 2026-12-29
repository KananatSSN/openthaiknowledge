"""ข้อ 18 — Seven different kinds in order, all cakes or all breads: P(8, 7) + P(9, 7) = 8! + 9!/2.

``check`` chooses the kinds first and then the order."""
from math import comb, factorial, perm

PARAMS = {'cakes': 8, 'breads': 9, 'days': 7}
ANSWER = 221760
VARIANTS = [{'cakes': 7}, {'days': 5}, {'breads': 7, 'days': 6}]


def solve(cakes=8, breads=9, days=7):
    return perm(cakes, days) + perm(breads, days)


def check(cakes=8, breads=9, days=7):
    return (comb(cakes, days) + comb(breads, days)) * factorial(days)
