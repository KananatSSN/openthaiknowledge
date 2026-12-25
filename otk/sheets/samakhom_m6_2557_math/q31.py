"""ข้อ 31 — taking away the choices that miss a year, 18060 of C(20, 6) = 38760 are left: 301/646.

``years`` are the numbers of members and ``k`` the 6. ``solve`` adds and subtracts; ``check`` lists the choices."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'years': (4, 4, 5, 7), 'k': 6}
ANSWER = Fraction(301, 646)
VARIANTS = [{'k': 4}, {'years': (2, 3, 4), 'k': 3}, {'years': (1, 2, 5, 6), 'k': 5}]


def solve(years, k):
    n = sum(years)
    good = sum((-1) ** r * comb(n - sum(out), k) for r in range(len(years) + 1) for out in combinations(years, r))
    return Fraction(good, comb(n, k))


def check(years, k):
    people = [y for y, c in enumerate(years) for _ in range(c)]
    picks = [len(set(p)) == len(years) for p in combinations(people, k)]
    return Fraction(sum(picks), len(picks))
