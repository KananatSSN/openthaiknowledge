"""ข้อ 1 — an element of A counts when it is itself a subset of A; {c} and {b, c} fail because c alone is not in A.

``check`` builds A from frozen sets and intersects it with its power set."""
from itertools import combinations

PARAMS = {'atoms': 'ab', 'sets': ('c', 'a', 'ab', 'bc')}
ANSWER = 2
VARIANTS = [{'atoms': 'abc'}, {'sets': ('c', 'a', 'ab', 'bc', 'b')}]


def solve(atoms='ab', sets=('c', 'a', 'ab', 'bc')):
    return sum(set(s) <= set(atoms) for s in sets)


def check(atoms='ab', sets=('c', 'a', 'ab', 'bc')):
    A = [*atoms, *map(frozenset, sets)]
    power = {frozenset(c) for k in range(len(A) + 1) for c in combinations(A, k)}
    return len(power & set(A))
