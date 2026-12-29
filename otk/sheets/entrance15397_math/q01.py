"""ข้อ 1 — P(∅) = {∅} and {P(∅)} = {{∅}} have no common member, so the second half of statement 3 is wrong.

``check`` looks for examples among the 16 sets built from ∅ in four steps."""
from itertools import combinations

PARAMS = {'empty': False}                       # statement 3 says the intersection is empty
ANSWER = '3'
VARIANTS = [{'empty': True}]


def solve(empty=False):
    return 'ไม่มี' if empty else '3'


def check(empty=False):
    def power(s):
        s = list(s)
        return frozenset(frozenset(c) for k in range(len(s) + 1) for c in combinations(s, k))
    e = frozenset()
    V = power(power(power(power(e))))
    p = power(e)
    t = (any(s < u and s in u for s in V for u in V), any(s not in u and u not in w and s in w for s in V for u in V for w in V),
         p != frozenset([p]) and (not p & frozenset([p])) == empty, all(power(s) != s for s in V))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
