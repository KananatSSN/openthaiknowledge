"""ข้อ 30 — From A straight, over B, over B–C–D, over C–B and over C–D.

``check`` follows the boats; w lists the routes (J: home, M: the shore)."""
from itertools import permutations

PARAMS = {'w': ('JA', 'AB', 'AC', 'AM', 'BC', 'BM', 'CD', 'DM')}
ANSWER = 5
VARIANTS = [{'w': ('JA', 'AB', 'AC', 'BC', 'BM', 'CD', 'DM')}]


def solve(w=('JA', 'AB', 'AC', 'AM', 'BC', 'BM', 'CD', 'DM')):
    near = {p: {t for r in w if p in r for t in r if t != p} for p in 'JABCDM'}
    def ways(at, seen):
        return 1 if at == 'M' else sum(ways(t, seen | {t}) for t in near[at] - seen)
    return ways('J', {'J'})


def check(w=('JA', 'AB', 'AC', 'AM', 'BC', 'BM', 'CD', 'DM')):
    ok = {frozenset(r) for r in w}
    return sum(all(frozenset(p) in ok for p in zip(way, way[1:])) for k in range(5) for t in permutations('ABCD', k) for way in [('J', *t, 'M')])
