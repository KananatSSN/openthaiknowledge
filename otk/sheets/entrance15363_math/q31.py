"""ข้อ 31 — two of the 6 women, one of the other 7 men, then 4! ways to share the jobs.

``check`` lists the teams."""
from itertools import combinations
from math import comb, factorial

PARAMS = {'women': 6, 'men': 8}
ANSWER = 2520
VARIANTS = [{'women': 5}, {'men': 6}]


def solve(women=6, men=8):
    return comb(women, 2) * (men - 1) * factorial(4)


def check(women=6, men=8):
    people = range(women + men)         # women first, ดำ is the last
    teams = [t for t in combinations(people, 4) if sum(p < women for p in t) == 2 and women + men - 1 in t]
    return 24 * len(teams)
