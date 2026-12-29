"""ข้อ 30 — ก 6!/(2! 2! 2!) = 90; ข 20 + 15 + 6 + 1 = 42.

``check`` lists the orders and the choices of questions."""
from itertools import permutations, product
from math import comb

PARAMS = {'first': 90, 'second': 43}
ANSWER = 'ก'
VARIANTS = [{'second': 42}, {'first': 720}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(first=90, second=43):
    return _label(comb(6, 2) * comb(4, 2) == first, sum(comb(6, k) for k in range(3, 7)) == second)


def check(first=90, second=43):
    return _label(len(set(permutations('aabbcc'))) == first, sum(sum(p) >= 3 for p in product((0, 1), repeat=6)) == second)
