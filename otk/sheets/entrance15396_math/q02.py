"""ข้อ 2 — ∅ ∪ {∅} = {∅} but ∅ ∩ {∅} = ∅.

``check`` tests the statements on small sets."""
from itertools import combinations

PARAMS = {'right': 'intersection'}              # statement 3: ∅ ∩ {∅} or ∅ ∪ {∅} on the right
ANSWER = '3'
VARIANTS = [{'right': 'union'}]


def solve(right='intersection'):
    return '3' if right == 'intersection' else 'ไม่มี'


def check(right='intersection'):
    def subsets(s):
        return [frozenset(c) for k in range(len(s) + 1) for c in combinations(sorted(s), k)]
    P = subsets('123')
    one = [s for s in subsets('') if s < frozenset()] == []
    two = all(a & (b | c) <= b for a in P for b in P for c in P if not a & c)
    e = frozenset()
    s = frozenset([e])
    three = e | s == (e & s if right == 'intersection' else e | s)
    E, U = frozenset('ac'), subsets('abcdef')
    four = all('d' in b for a in U for b in U if E <= a and E <= b and len(a) == 3 and len(b) == 4
               and {'b', 'd'} <= a | b and 'b' in a)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
