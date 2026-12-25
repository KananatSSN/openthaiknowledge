"""ข้อ 2 — (p ∧ ∼q) ⇒ ∼p is ∼p ∨ q, the same as p ⇒ q: choice 3 is a tautology.

``end`` is what follows the last arrow of choices 2 to 4 (choice 1 keeps q ⇒ p for the printed 'p→q'). The answer lists the tautologies. ``check`` looks for a false row."""
from itertools import product

PARAMS = {'end': 'p→q'}
ANSWER = (3,)
VARIANTS = [{'end': 'q→p'}, {'end': '∼p∨∼q'}, {'end': 'T'}]


def solve(end):
    imp = lambda u, v: not u or v
    last = {'p→q': imp, 'q→p': lambda p, q: imp(q, p), '∼p∨∼q': lambda p, q: not p or not q, 'T': lambda p, q: True}[end]
    rows = list(product((True, False), repeat=2))
    starts = (lambda p, q: imp(p, q), lambda p, q: not p or not q, lambda p, q: imp(p and not q, not p),
              lambda p, q: imp(p and q, not q))
    return tuple(i for i, f in enumerate(starts, 1)
                 if all(imp(f(p, q), imp(q, p) if i == 1 and end == 'p→q' else last(p, q)) for p, q in rows))


def check(end):
    # the rows (p, q) at which each part is false
    false_end = {'p→q': {(1, 0)}, 'q→p': {(0, 1)}, '∼p∨∼q': {(1, 1)}, 'T': set()}[end]
    false_start = ({(1, 0)}, {(1, 1)}, {(1, 0)}, {(1, 1)})
    ends = ({(0, 1)} if end == 'p→q' else false_end,) + (false_end,) * 3
    return tuple(i for i, (s, e) in enumerate(zip(false_start, ends), 1) if e <= s)
