"""ข้อ 41 — 45 = 40 + 5 or 36 + 9: C(10, 5) + C(10, 9)² = 252 + 100 = 352.

45 is ``s``. ``check`` adds the questions one at a time."""
from math import comb

PARAMS = {'s': 45}
ANSWER = 352
VARIANTS = [{'s': 50}, {'s': 20}, {'s': 47}]


def solve(s):
    return sum(comb(10, a) * comb(10, s - 4 * a) for a in range(11) if 0 <= s - 4 * a <= 10)


def check(s):
    ways = {0: 1}
    for mark in [4] * 10 + [1] * 10:
        after = dict(ways)
        for total, n in ways.items():
            after[total + mark] = after.get(total + mark, 0) + n
        ways = after
    return ways.get(s, 0)
