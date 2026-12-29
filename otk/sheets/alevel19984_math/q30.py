"""ข้อ 30 — Chemistry has 4 half-days before Wednesday and the rest fill 5·4·3 ways; 48 of the 240 leave a day empty: 192.

Each half-day holds at most one subject (two copies of the paper key 192).
``check`` places the subjects one by one."""
from itertools import permutations
from math import perm

PARAMS = {'subjects': 4}
ANSWER = 192
VARIANTS = [{'subjects': 3}, {'subjects': 5}, {'subjects': 6}]


def solve(subjects=4):
    n = subjects
    empty_wed = perm(4, n)
    empty_mon_or_tue = 2 * 2 * perm(3, n - 1)
    return 4 * perm(5, n - 1) - empty_wed - empty_mon_or_tue


def check(subjects=4):
    # half-days 0–5, two to a day; the first subject is chemistry
    return sum(p[0] < 4 and {h // 2 for h in p} == {0, 1, 2} for p in permutations(range(6), subjects))
