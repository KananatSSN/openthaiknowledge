"""ข้อ 1 — The two one-sided differences are {1} and {{1}}, so the union has 2 members and 2² = 4 subsets.

``check`` counts with |A| + |B| − 2|A ∩ B|."""
PARAMS = {'B': ('0', '{1}', '{0,1}')}
ANSWER = 4
VARIANTS = [{'B': ('0', '{1}')}]
A = ('0', '1', '{0,1}')


def solve(B=PARAMS['B']):
    return 2 ** len(set(A) ^ set(B))


def check(B=PARAMS['B']):
    return 2 ** (len(A) + len(B) - 2 * sum(x in B for x in A))
