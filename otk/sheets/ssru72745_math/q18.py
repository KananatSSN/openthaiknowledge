"""ข้อ 14.1 — α = (1 2)²(2 3)³(3 4)⁴ ⋯ (N−1 N)^N in S_N (N = 100): even powers of a transposition vanish, so α = (2 3)(4 5)⋯(98 99),
disjoint transpositions: ∘(α) = 2 and α²⁵⁶⁸ = identity.

The answer is (∘(α), whether α^E is the identity). ``check`` multiplies the permutations out.
"""

from ._grp import compose, cycle

PARAMS = {"N": 100, "E": 2568}
ANSWER = (2, True)
VARIANTS = [{"N": 10}, {"E": 2567}, {"N": 2}]


def solve(N=100, E=2568):
    kept = [i for i in range(1, N) if (i + 1) % 2 == 1]          # (i i+1) with an odd exponent i + 1
    order = 2 if kept else 1
    return (order, E % order == 0)


def check(N=100, E=2568):
    ident = tuple(range(N))
    alpha = ident
    for i in range(1, N):
        t = cycle(N, i, i + 1)
        for _ in range(i + 1):
            alpha = compose(alpha, t)
    k, x = 1, alpha
    while x != ident:
        x, k = compose(x, alpha), k + 1
    p = ident
    for _ in range(E % k):
        p = compose(p, alpha)
    return (k, p == ident)
