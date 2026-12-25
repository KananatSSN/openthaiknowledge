"""ข้อ 1 — A ∩ B = B, so B ⊂ A. A′ ∪ B′ = B′ has 10 members, B has 2 and A has 2 + 4 = 6. C ⊂ A meets B: 2⁶ − 2⁴ = 48.

``U``, ``out`` and ``only`` are the 12, 10 and 4. ``check`` lists the subsets of A."""
from itertools import combinations

PARAMS = {'U': 12, 'out': 10, 'only': 4}
ANSWER = 48
VARIANTS = [{'out': 9}, {'only': 2}, {'U': 10, 'out': 7, 'only': 1}]


def solve(U, out, only):
    b = U - out
    return 2 ** (b + only) - 2 ** only


def check(U, out, only):
    B = set(range(U - out))
    A = B | set(range(100, 100 + only))
    return sum(bool(B & set(c)) for k in range(len(A) + 1) for c in combinations(A, k))
