"""ข้อ 2 — (p ∧ ∼q) ∨ ∼p is ∼p ∨ ∼q, and the right side is r. So it is (p ∧ q) ∨ r = (p ∨ r) ∧ (q ∨ r), choice 3.

``left`` picks the first bracket: p ∧ ∼q (1) or p ∧ q (0). The answer lists the equivalent choices. ``check`` compares the sets of rows."""
from itertools import product

PARAMS = {'left': 1}
ANSWER = (3,)
VARIANTS = [{'left': 0}, {'left': 2}, {'left': 3}]
LEFT = (lambda p, q: (p and q) or not p, lambda p, q: (p and not q) or not p, lambda p, q: p, lambda p, q: q)


def solve(left):
    rows = list(product((True, False), repeat=4))
    want = [not LEFT[left](p, q) or r for p, q, r, s in rows]
    choices = (lambda p, q, r, s: not p or r, lambda p, q, r, s: not q or r,
               lambda p, q, r, s: (p or r) and (q or r), lambda p, q, r, s: (q or r) and (q or s))
    return tuple(i for i, f in enumerate(choices, 1) if [f(*v) for v in rows] == want)


def check(left):
    U = set(range(16))
    P, Q, R, S = ({v for v in U if v >> k & 1} for k in range(4))
    first = {0: (P & Q) | (U - P), 1: (P - Q) | (U - P), 2: P, 3: Q}[left]
    whole = (U - first) | ((R | S) & (R | (U - S)))
    sets = ((U - P) | R, (U - Q) | R, (P | R) & (Q | R), (Q | R) & (Q | S))
    return tuple(i for i, s in enumerate(sets, 1) if s == whole)
