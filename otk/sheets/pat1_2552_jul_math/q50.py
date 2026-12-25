"""ข้อ 50 — when ง is second ข is third (6 points), otherwise ข is second (8 points): 2·6 + 4·8 = 44.

ง is second in ``times`` = 2 of the 6 races. ``check`` finds the points of ข in every possible order."""
from itertools import permutations

PARAMS = {'times': 2}
ANSWER = 44
VARIANTS = [{'times': 0}, {'times': 6}, {'times': 3}]


def solve(times):
    return 6 * times + 8 * (6 - times)


def check(times):
    points = (10, 8, 6, 4, 2)
    second, other = [], []
    for r in permutations('กขคงจ'):
        if r.index('ข') < r.index('ค') and {r[0], r[4]} == {'ก', 'จ'}:
            (second if r[1] == 'ง' else other).append(points[r.index('ข')])
    return times * min(second) + (6 - times) * min(other)
