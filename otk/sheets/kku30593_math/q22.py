"""ข้อ 22 — P(5, 4)/C(5, 4) = 120/5 = 24 = 4!.

The answer is the quotient. ``check`` lists arrangements and selections."""

PARAMS = {'n': 5, 'r': 4}
ANSWER = 24
VARIANTS = [{'r': 3}, {'n': 7, 'r': 2}, {'r': 5}]


def solve(n=5, r=4):
    import math
    return math.perm(n, r) // math.comb(n, r)


def check(n=5, r=4):
    from itertools import combinations, permutations
    return len(list(permutations(range(n), r))) // len(list(combinations(range(n), r)))
