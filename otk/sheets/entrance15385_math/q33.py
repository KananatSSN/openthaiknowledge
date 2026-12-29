"""ข้อ 33 — the denial is ∀x[~P ∨ Q]; 1, 2 and 3 all say that.

``check`` tries every P and Q on a universe of three."""
from itertools import product

PARAMS = {'bar': True}                          # the ~ on Q
ANSWER = '4'
VARIANTS = [{'bar': False}]


def solve(bar=True):
    return '4' if bar else '1, 2, 3, 4'


def check(bar=True):
    wrong = set()
    for v in product(product((True, False), repeat=2), repeat=3):
        goal = not any(p and (q != bar) for p, q in v)
        said = (all(not p or q for p, q in v), all(q or not p for p, q in v), all(q or not p for p, q in v), all(p or not q for p, q in v))
        wrong |= {i for i, s in enumerate(said, 1) if s != goal}
    return ', '.join(map(str, sorted(wrong)))
