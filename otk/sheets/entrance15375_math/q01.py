"""ข้อ 1 — A has 5 members and P(A) has 32; they share ∅ and {∅}, so 30 + 3 = 33.

The members of A are written as text. ``check`` lists the subsets."""
from itertools import combinations

PARAMS = {'A': ('0', '{}', '{1}', '{{}}', '{1,2}')}
ANSWER = 33
VARIANTS = [{'A': ('0', '1', '{}', '{1}', '{{}}')}, {'A': ('0', '1', '{1}')}]


def solve(A=PARAMS['A']):
    def inside(m):                      # is this member of A also a subset of A?
        return m[0] == '{' and all(x in A for x in m[1:-1].split(',') if x)
    return 2 ** len(A) + len(A) - 2 * sum(inside(m) for m in A)


def check(A=PARAMS['A']):
    subsets = {'{' + ','.join(c) + '}' for n in range(len(A) + 1) for c in combinations(A, n)}
    return len(subsets ^ set(A))
