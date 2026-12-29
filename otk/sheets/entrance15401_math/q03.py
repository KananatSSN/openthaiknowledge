"""ข้อ 3 — 2 is the contrapositive of "a ∈ A implies a ∈ B".

``check`` tests all pairs of subsets of a 3-element set."""
from itertools import combinations

PARAMS = {'goal': 'A in B'}
ANSWER = '2'
VARIANTS = [{'goal': 'B in A'}]


def solve(goal='A in B'):
    return '2' if goal == 'A in B' else '1'


def check(goal='A in B'):
    U = range(3)
    S = [set(c) for k in range(4) for c in combinations(U, k)]
    rules = (lambda a, b: all(x not in b for x in U if x not in a), lambda a, b: all(x not in a for x in U if x not in b),
             lambda a, b: any(x in b for x in a), lambda a, b: any(x not in a for x in b))
    return ', '.join(str(i) for i, r in enumerate(rules, 1) if all((a <= b if goal == 'A in B' else b <= a) for a in S for b in S if r(a, b))) or '5'
