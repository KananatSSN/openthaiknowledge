"""ข้อ 2 — ∼p → r means p ∨ r, which p ∧ q makes true but p ∨ q does not: (p ∧ q) → (∼p → r).

``x`` is the letter in the second bracket and ``neg`` its negation. ``check`` uses truth tables."""
from itertools import product

PARAMS = {'x': 'p', 'neg': True}
ANSWER = '(p ∧ q) → (∼p → r)'
VARIANTS = [{'x': 'q'}, {'neg': False}, {'x': 'q', 'neg': False}]


def solve(x='p', neg=True):
    # the second bracket holds x or r exactly when it is written ∼x → r or x ∨ r
    return f'(p ∧ q) → (∼{x} → r)' if neg else f'(p ∧ q) → ({x} ∨ r)'


def check(x='p', neg=True):
    left = {'p ∨ q': lambda p, q: p or q, 'p ∧ q': lambda p, q: p and q, 'p → q': lambda p, q: not p or q}
    right = {'→': lambda a, r: not a or r, '∨': lambda a, r: a or r}
    sign = '∼' if neg else ''
    out = []
    for a, c in (('p ∨ q', '→'), ('p ∧ q', '→'), ('p ∨ q', '∨'), ('p ∧ q', '∨'), ('p → q', '∨')):
        rows = product((True, False), repeat=3)
        if all(not left[a](p, q) or right[c]((p if x == 'p' else q) != neg, r) for p, q, r in rows):
            out.append(f'({a}) → ({sign}{x} {c} r)')
    return ', '.join(out)
