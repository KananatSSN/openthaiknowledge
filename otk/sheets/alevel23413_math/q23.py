"""ข้อ 23 — Either 6 of the 9 chocolates or 8 of the 12 cookies: C(9, 6) + C(12, 8) = 84 + 495 = 579.

``check`` lists the choices."""
from itertools import combinations
from math import comb

PARAMS = {'choc': (9, 6), 'cookie': (12, 8)}
ANSWER = 579
VARIANTS = [{'choc': (9, 4)}, {'cookie': (10, 8)}, {'choc': (7, 2), 'cookie': (6, 3)}]


def solve(choc=(9, 6), cookie=(12, 8)):
    return comb(*choc) + comb(*cookie)


def check(choc=(9, 6), cookie=(12, 8)):
    gifts = {frozenset(('choc', i) for i in c) for c in combinations(range(choc[0]), choc[1])}
    gifts |= {frozenset(('cookie', i) for i in c) for c in combinations(range(cookie[0]), cookie[1])}
    return len(gifts)
