"""ข้อ 1 — P(A) has 2⁶ = 64 members; ∅ and {1} are the only subsets of A that are also members of A, so 64 − 2.

The members of A are written as text, sets with their members in order. ``check`` lists the subsets."""
from itertools import combinations

PARAMS = {'A': ('{}', '0', '1', '{1}', '{1,2}', '{3}')}
ANSWER = 62
VARIANTS = [{'A': ('{}', '0', '1', '2', '{1}', '{1,2}', '{3}')}, {'A': ('0', '1', '{1}', '{3}')}]


def solve(A=PARAMS['A']):
    def inside(member):                 # is this member of A also a subset of A?
        return member[0] == '{' and all(x in A for x in member[1:-1].split(',') if x)
    return 2 ** len(A) - sum(inside(m) for m in A)


def check(A=PARAMS['A']):
    plain = sorted(A, key=lambda x: (len(x), x))
    subsets = ['{' + ','.join(c) + '}' for n in range(len(A) + 1) for c in combinations(plain, n)]
    return sum(s not in A for s in subsets)
