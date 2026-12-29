"""ข้อ 1 — C lies in B and does not meet A, so A ∩ B ⊂ B ⊂ B ∪ C always holds.

``check`` tries every such choice of sets on five points."""
from itertools import product

PARAMS = {'c_meets_a': False}
ANSWER = 3
VARIANTS = [{'c_meets_a': True}]                # C inside A ∩ B: then A ∪ C = A, still not B
LAWS = (lambda a, b, c, u: a | c == b, lambda a, b, c, u: not (a & b) | c, lambda a, b, c, u: a & b <= b | c,
        lambda a, b, c, u: a - b <= c, lambda a, b, c, u: b - c <= u - a)


def solve(c_meets_a=False):
    # regions: 1 = A only, 2 = A ∩ B, 3 = B only, 4 = C, 5 = outside
    a, b, c, u = {1, 2}, {2, 3, 4}, {4}, {1, 2, 3, 4, 5}
    if c_meets_a:
        a = a | {4}
    good = [i for i, law in enumerate(LAWS, 1) if law(a, b, c, u)]
    return good[0] if not c_meets_a else good


def check(c_meets_a=False):
    u, ok = frozenset(range(5)), {1, 2, 3, 4, 5}
    for kind in product(range(5), repeat=5):    # the region of each point
        a = frozenset(p for p in u if kind[p] in ((0, 1, 3) if c_meets_a else (0, 1)))
        b = frozenset(p for p in u if kind[p] in (1, 2, 3))
        c = frozenset(p for p in u if kind[p] == 3)
        if set(kind) == {0, 1, 2, 3, 4}:
            ok = {i for i in ok if LAWS[i - 1](a, b, c, u)}
    return min(ok) if not c_meets_a else sorted(ok)
