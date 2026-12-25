"""ข้อ 31 — n(P(P(B))) = 16 gives n(B) = 2; n(B ∪ C) = 4 gives n(C) = 3, so n(C − A) = 1, n(A − C) = 3 and n(A) = 5: 32.

The factor 4 is 2^``shift``; bc = n(B ∩ C), ac = n(A ∩ C). ``check`` tries every size of the five Venn regions (B ⊂ A)."""
from itertools import product

PARAMS = {'shift': 2, 'bc': 1, 'ac': 2}
ANSWER = 32
VARIANTS = [{'shift': 1}, {'shift': 3}, {'ac': 3}, {'bc': 0}]


def solve(shift, bc, ac):
    c = 4 - 2 + bc
    return 2 ** ((c - ac + shift) + ac)


def check(shift, bc, ac):
    found = set()
    for b_c, b_only, a_c, a_only, c_only in product(range(7), repeat=5):
        if (2 ** 2 ** (b_c + b_only) == 16 and 2 ** (b_c + b_only + a_c + c_only) == 16 and b_c == bc
                and b_c + a_c == ac and 2 ** (b_only + a_only) == 2 ** shift * 2 ** c_only):
            found.add(2 ** (b_c + b_only + a_c + a_only))
    return found.pop() if len(found) == 1 else None
