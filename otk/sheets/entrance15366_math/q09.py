"""ข้อ 9 — A shares nothing with B or C, so B and C both hold just the two members outside A: B = C = {b, c} and d is in A.

``check`` lists the sets that fit."""
from itertools import combinations, product

PARAMS = {'member': 'd', 'same': True}
ANSWER = 'ก, ข'
VARIANTS = [{'member': 'b'}, {'same': False}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(member='d', same=True):
    return _label(member in 'ad', same)


def check(member='d', same=True):
    pairs = [set(p) for p in combinations('abcd', 2)]
    fits = [(A, B, C) for A, B, C in product(pairs, repeat=3)
            if 'a' in A and 'b' in B and 'c' in C and len(A | B | C) == 4 and not A & B and not A & C]
    assert fits
    return _label(all(member in A for A, _, _ in fits), all((B == C) == same for _, B, C in fits))
