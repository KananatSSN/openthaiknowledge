"""ข้อ 2 — with q ∧ r true the second sentence is p ∨ p = p; with p false p ⇒ q is true and the sentence is r. Both are right.

``qr`` and ``p`` are the values given in ก and ข. The answer is (ก, ข). ``check`` uses truth tables."""
from itertools import product

PARAMS = {'qr': True, 'p': False}
ANSWER = (True, True)
VARIANTS = [{'qr': False}, {'p': True}, {'qr': False, 'p': True}]


def solve(qr, p):
    # q ∧ r false makes the implication true for every p; p true leaves q ∧ r in place of r
    return qr, not p


def check(qr, p):
    B = (True, False)
    first = all(a == (a or (not (b and c) or a)) for a, b, c in product(B, repeat=3) if (b and c) == qr)
    second = all(c == ((not a or b) and c) for a, b, c in product(B, repeat=3) if a == p)
    return first, second
