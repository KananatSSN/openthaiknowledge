"""ข้อ 20 — ABCDEF, ABFEDC, ACDEBF, ACDEFB and ACBFED.

``check`` goes from village to village; r lists the roads."""
from itertools import permutations

PARAMS = {'r': ['AB', 'AC', 'BC', 'BE', 'BF', 'CD', 'DE', 'EF']}
ANSWER = 5
VARIANTS = [{'r': ['AB', 'AC', 'BC', 'BE', 'BF', 'CD', 'DE']}]


def solve(r=['AB', 'AC', 'BC', 'BE', 'BF', 'CD', 'DE', 'EF']):
    way = set(r) | {x[::-1] for x in r}
    return sum(all(a + b in way for a, b in zip(('A', *p), p)) for p in permutations('BCDEF'))


def check(r=['AB', 'AC', 'BC', 'BE', 'BF', 'CD', 'DE', 'EF']):
    paths = ['A']
    for _ in range(5):
        paths = [p + c for p in paths for c in 'BCDEF' if c not in p and (p[-1] + c in r or c + p[-1] in r)]
    return len(paths)

