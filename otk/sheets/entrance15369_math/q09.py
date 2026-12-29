"""ข้อ 9 — the denial of ∃x[P ∧ ~Q] is ∀x[~P ∨ Q] = ∀x[P → Q].

``check`` tries every P and Q on a universe of three."""
from itertools import product

PARAMS = {'negate': True}
ANSWER = '3'
VARIANTS = [{'negate': False}]


def solve(negate=True):
    return '3' if negate else 'ไม่มี'           # none of the options is ∃x[P ∧ ~Q] itself


def check(negate=True):
    left = {1, 2, 3, 4}
    for v in product(product((True, False), repeat=2), repeat=3):
        goal = any(p and not q for p, q in v) != negate
        said = (all(not p or not q for p, q in v), any(p or q for p, q in v), all(not p or q for p, q in v),
                any(not q or p for p, q in v))
        left &= {i for i, s in enumerate(said, 1) if s == goal}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
