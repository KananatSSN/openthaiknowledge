"""ข้อ 90 — Each digit stands 24 times in each place: 24 · 15 · 11111 = 3,999,960.

``check`` adds the numbers; last replaces the digit 5."""
from itertools import permutations

PARAMS = {'last': 5}
ANSWER = 3999960
VARIANTS = [{'last': 9}]


def solve(last=5):
    return 24 * (10 + last) * 11111


def check(last=5):
    return sum(int(''.join(p)) for p in permutations('1234' + str(last)))
