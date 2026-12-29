"""ข้อ 10 — 2⁴ = 16 relations, 2² = 4 functions, 2 constant ones; the identity is its own inverse.

``check`` lists them."""
from itertools import combinations, product

PARAMS = {'n': 2}                               # the number of members of A
ANSWER = '2'
VARIANTS = [{'n': 1}]


def solve(n=2):
    t = (2 ** (n * n) == 4, n ** n == 4, n == 1, False)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def check(n=2):
    A = range(n)
    pairs = list(product(A, A))
    rel = [r for k in range(len(pairs) + 1) for r in combinations(pairs, k)]
    fun = [r for r in rel if sorted(x for x, y in r) == list(A)]
    const = [r for r in fun if len({y for x, y in r}) == 1]
    inverse = [r for r in fun if len({y for x, y in r}) == len(r)]
    t = (len(rel) == 4, len(fun) == 4, len(const) == 1, not inverse)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
