"""ข้อ 1 — A = {2, 4, 6, 8}, A′ has 6 members, so n(A′ ∪ B) = 6 + n(A ∩ B) = 7 and n(A ∩ B) = 1.

3 ∉ A′ − B puts 3 in B. The answer is the option that must hold (``total`` is n(A′ ∪ B)).
``check`` runs through every subset B of U."""
from itertools import combinations

PARAMS = {'total': 7}
ANSWER = 'n(A ∩ B) = 1'
VARIANTS = [{'total': 6}, {'total': 8}, {'total': 10}]


def solve(total=7):
    k = total - 6                                # n(A ∩ B); B also holds 3 and maybe more of A′
    return {0: 'B ⊂ A′', 1: 'n(A ∩ B) = 1'}.get(k, 'ไม่มี')


def check(total=7):
    U, A = set(range(1, 11)), {2, 4, 6, 8}
    options = {
        'B ⊂ A′': lambda B: B <= U - A,
        '5 ∈ A ∩ B': lambda B: 5 in A & B,
        'n(A ∩ B) = 1': lambda B: len(A & B) == 1,
        'n(B) = 1': lambda B: len(B) == 1,
        'n(A ∪ B) = 4': lambda B: len(A | B) == 4,
    }
    fits = [set(c) for r in range(11) for c in combinations(U, r)
            if 3 in c and len((U - A) | set(c)) == total]
    return '; '.join(o for o, f in options.items() if all(map(f, fits))) or 'ไม่มี'
