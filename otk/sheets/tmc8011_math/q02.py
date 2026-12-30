"""ข้อ 2 — 1 and 3 always hold; 2 fails for A = {1}, B = {2}, and P(∅) = {∅}.

``check`` tests all pairs of subsets of a small set; nested = True takes only A ⊂ B."""
from itertools import combinations

PARAMS = {'nested': False}
ANSWER = '1, 3'
VARIANTS = [{'nested': True}]


def solve(nested=False):
    return '1, 2, 3' if nested else '1, 3'


def check(nested=False):
    def power(s):
        return {frozenset(c) for n in range(len(s) + 1) for c in combinations(sorted(s), n)}
    sets = power({1, 2, 3})
    good = [True] * 3
    for A in sets:
        for B in sets:
            if A <= B or not nested:
                rows = (power(A) & power(B) == power(A & B), power(A) | power(B) == power(A | B), power(A) != power(B) or A == B)
                good = [p and q for p, q in zip(good, rows)]
    return ', '.join(k for k, ok in zip('1234', [*good, power(set()) == set()]) if ok)
