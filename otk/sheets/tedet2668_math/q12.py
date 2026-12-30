"""ข้อ 12 — 1 > 3 > 2 > 4 > 5.

``check`` tries all orders; w lists the weighings, the heavier ball first."""
from itertools import permutations

PARAMS = {'w': ('13', '12', '24', '34', '45', '32')}
ANSWER = 5
VARIANTS = [{'w': ('13', '12', '24', '34', '54', '35')}]


def solve(w=('13', '12', '24', '34', '45', '32')):
    light = set('12345') - {x[0] for x in w}
    return int(light.pop()) if len(light) == 1 else None


def check(w=('13', '12', '24', '34', '45', '32')):
    ends = {p[4] for p in permutations('12345') if all(p.index(a) < p.index(b) for a, b in w)}
    return int(ends.pop()) if len(ends) == 1 else None

