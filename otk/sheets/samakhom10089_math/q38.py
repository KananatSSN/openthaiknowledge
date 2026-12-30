"""ข้อ 38 — A − B has nothing from B and B − C is inside B, so both are empty: A ⊂ B ⊂ C and both statements hold.

``check`` tests all sets of three elements; other uses the condition A − B = C − B instead."""
from itertools import product

PARAMS = {'other': False}
ANSWER = '1, 2'
VARIANTS = [{'other': True}]


def solve(other=False):
    # A = C ∪ {x} with x in B breaks (1); A = C = {x}, B = ∅ breaks (2)
    return 'ไม่มี' if other else '1, 2'


def check(other=False):
    one = two = True
    for A, B, C in product(range(8), repeat=3):
        if A & ~B == (C & ~B if other else B & ~C):
            one &= A & ~C == 0
            two &= A | B == B & C
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok) or 'ไม่มี'
