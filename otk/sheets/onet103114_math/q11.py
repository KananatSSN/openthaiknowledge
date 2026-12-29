"""ข้อ 11 — A does not meet C or its part B, so (A ∪ B) ∩ C = B ∩ C = B; the others fail.

``inside`` tells whether B ⊂ C is given. The answer lists the options that must hold.
``check`` goes through the nonempty subsets of a four-member set."""
from itertools import product

PARAMS = {'inside': True}
ANSWER = '3'
VARIANTS = [{'inside': False}]


def solve(inside=True):
    # with B ⊂ C, members lie in: A only, B and C, C only, none. Without it also B only and A ∩ B.
    regions = [(1, 0, 0), (0, 1, 1), (0, 0, 1), (0, 0, 0)] + ([] if inside else [(0, 1, 0), (1, 1, 0)])
    same = all(((a or b) and c) == b for a, b, c in regions)
    return '3' if same else 'ไม่มี'


def check(inside=True):
    U = frozenset(range(4))
    subsets = [frozenset(i for i in range(4) if m >> i & 1) for m in range(1, 16)]
    left = {1, 2, 3, 4, 5}
    for A, B, C in product(subsets, repeat=3):
        if A & C or (inside and not B <= C):
            continue
        holds = (A & B == B & C, not (A & B) | C, (A | B) & C == B, A - B == C - B, not B | C <= U - A)
        left -= {i for i, t in enumerate(holds, 1) if not t}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
