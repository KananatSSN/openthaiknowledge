"""ข้อ 13 — n(A ∪ B) = m + n means A ∩ B = ∅; then A ∪ B′ = B′ ≠ U because B is not empty.

``check`` runs through pairs of sets that are not empty; apart = False takes the sets with a common element instead."""
from itertools import combinations

PARAMS = {'apart': True}
ANSWER = 'ง'
VARIANTS = [{'apart': False}]


def solve(apart=True):
    # with a common element the first, second, third and fifth statements fail too, and the fourth holds for B ⊂ A
    return 'ง' if apart else 'ก, ข, ค, ง, จ'


def check(apart=True):
    U = frozenset(range(4))
    sets = [frozenset(c) for n in range(1, 5) for c in combinations(U, n)]

    def power(s):
        return {frozenset(c) for n in range(len(s) + 1) for c in combinations(s, n)}
    good = [True] * 5
    for A in sets:
        for B in sets:
            if (len(power(A | B)) == 2 ** (len(A) + len(B))) == apart:
                rows = (A <= U - B, B & (U - A) == B, A | B == (A - B) | (B - A), A | (U - B) == U,
                        len(power(A) | power(B)) == 2 ** len(A) + 2 ** len(B) - 1)
                good = [p and q for p, q in zip(good, rows)]
    return ', '.join(k for k, ok in zip('กขคงจ', good) if not ok)
