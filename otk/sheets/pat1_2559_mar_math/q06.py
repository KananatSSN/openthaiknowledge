"""ข้อ 6 — ก: A = {0}, C = ∅, B = {∅} breaks it. ข: the right side is A ∪ B, so A = {1}, B = C = ∅ breaks it.
ค: {1, 2} is in P({1} ∪ {2}) but in neither power set. All three are wrong.

``join`` "&" turns the right side of ข into (A ∪ B) ∩ (B ∪ C), and ``turned`` swaps the two sides of ค. ``check`` tries all subsets of
{0, ∅, {0}}."""
from itertools import product

PARAMS = {'join': '|', 'turned': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'join': '&'}, {'turned': True}, {'join': '&', 'turned': True}]


def solve(join, turned):
    # with join "&" the right side is (A ∪ B) ∩ (B ∪ C) = B ∪ (A ∩ C), which is B when A ∩ C ⊂ B
    return ('ข' if join == '&' else '') + ('ค' if turned else '') or 'ไม่มี'


def subsets(s):
    out = [frozenset()]
    for x in s:
        out += [t | {x} for t in out]
    return out


def check(join, turned):
    ok = [True] * 3
    for A, B, C in product(subsets((0, frozenset(), frozenset({0}))), repeat=3):
        if A & C in B:
            ok[0] &= A in B | C
        if A & C <= B:
            ok[1] &= B == ((A | B) | (B & C) if join == '|' else (A | B) & (B | C))
        whole, parts = set(subsets(A | B)), set(subsets(A)) | set(subsets(B))
        ok[2] &= parts <= whole if turned else whole <= parts
    return ''.join(n for n, t in zip('กขค', ok) if t) or 'ไม่มี'
