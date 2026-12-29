"""ข้อ 1 — A ⊂ B gives C − B ⊂ C − A, the reverse of (ก); (ข) fails when C has a member outside B.

``within`` adds the condition C ⊂ B. The answer lists the statements that always hold. ``check`` tries all subsets of {1, 2, 3}."""
from itertools import product

PARAMS = {'within': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'within': True}]


def solve(within=False):
    # each kind of member: in A (so in B), in B only, in neither; it may lie in C or not
    kinds = [(a, b, c) for a, b, c in product((0, 1), repeat=3) if a <= b and (not within or c <= b)]
    first = all(c * (1 - a) <= c * (1 - b) for a, b, c in kinds)
    second = all((1 - a) * c <= (1 - a) * b for a, b, c in kinds)
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'


def check(within=False):
    U = {1, 2, 3}
    subsets = [{x for x, take in zip(U, row) if take} for row in product((0, 1), repeat=3)]
    cases = [(A, B, C) for A in subsets for B in subsets for C in subsets if A <= B and (not within or C <= B)]
    true = ['ก'] if all(C - A <= C - B for A, B, C in cases) else []
    if all((U - A) & C <= (U - A) & B for A, B, C in cases):
        true.append('ข')
    return ', '.join(true) or 'ไม่มี'
