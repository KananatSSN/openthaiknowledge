"""ข้อ 3 — ก fails for A = B = {1}, C = ∅; ข fails for A = {1}, B = ∅; in ค, n(A − B) = 5 gives n(A ∩ B) = 4 and
n(B − A) = 3, so the power set has 8 members, not 16. All three are wrong.

The answer names the true statements, or 'ไม่มี'. ค has constants na, nb, n(P(A − B)) = pab and the claimed value.
``check`` tries every triple of subsets of {0, 1} for ก and ข and builds the sets of ค."""
from itertools import product

PARAMS = {'na': 9, 'nb': 7, 'pab': 32, 'claim': 16}
ANSWER = 'ไม่มี'
VARIANTS = [{'claim': 8}, {'na': 8}, {'nb': 10, 'claim': 32}]


def solve(na, nb, pab, claim):
    a, b, c = {1}, {1}, set()
    first = (a | b) & c == a & b                         # B ∩ C = ∅ and A ⊂ B ∪ C hold here
    a, b = {1}, set()
    second = a | (b & c) <= (a | c) & b
    third = 2 ** nb == claim * 2 ** na // pab            # n(B − A) = nb − (na − n(A − B))
    return ''.join(n for n, t in zip('กขค', (first, second, third)) if t) or 'ไม่มี'


def check(na, nb, pab, claim):
    subsets = [frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1})]
    first = second = True
    for A, B, C in product(subsets, repeat=3):
        if not B & C and A <= B | C:
            first &= (A | B) & C == A & B
        second &= A | (B & C) <= (A | C) & B
    only = 0
    while 2 ** only < pab:
        only += 1
    A = set(range(na))
    B = set(range(only, only + nb))
    assert len(A - B) == only
    third = 2 ** len(B - A) == claim
    return ''.join(n for n, t in zip('กขค', (first, second, third)) if t) or 'ไม่มี'
