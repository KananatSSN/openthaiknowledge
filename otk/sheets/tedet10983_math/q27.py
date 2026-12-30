"""ข้อ 27 — Each half has a pair and a single card.

``check`` counts the halves; c lists the cards."""
from itertools import permutations

PARAMS = {'c': '011355'}
ANSWER = 8
VARIANTS = [{'c': '211355'}]


def solve(c='011355'):
    found = set()
    for p in permutations(c):
        t = ''.join(p[:3]) + '.' + ''.join(p[3:])
        if all(2 * x in t for x in c if c.count(x) == 2) and t[0] != '0' and t[-1] != '0':
            found.add(t)
    return len(found)


def check(c='011355'):
    single = [x for x in c if c.count(x) == 1]
    pair = sorted({x for x in c if c.count(x) == 2})
    count = 0
    for left, right in (single, single[::-1]):
        # the pair of a half can be chosen in 2 ways, a half has 2 orders, but no 0 at the outer end
        count += len(pair) * (2 - (left == '0')) * (2 - (right == '0'))
    return count

