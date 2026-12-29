"""ข้อ 14 — the statement is (p ∧ q) ∨ (p ∧ ~q) ≡ p; only p ∨ ~q is something else.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'same': False}
ANSWER = '3'
VARIANTS = [{'same': True}]


def solve(same=False):
    simplified = ('p', 'p', 'p or not q', 'p')
    return ', '.join(str(i) for i, s in enumerate(simplified, 1) if (s == 'p') == same)


def check(same=False):
    options = (lambda p, q: (p and q) or (p and not q), lambda p, q: p and (q or not q), lambda p, q: p or not q,
               lambda p, q: p)
    rows = list(product((True, False), repeat=2))
    return ', '.join(str(i) for i, o in enumerate(options, 1)
                     if all(bool(o(p, q)) == bool((p and q) or (p and not q)) for p, q in rows) == same)
