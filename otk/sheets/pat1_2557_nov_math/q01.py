"""ข้อ 1 — S is false exactly when p is true and q is false, and (p ∧ ∼q) → (q ∧ r) is false in the same two rows: choice 3.

``false_rows`` are the rows (p, q, r) in which S is false. The answer lists the equivalent choices. ``check`` uses arithmetic
modulo 2."""
from itertools import product

PARAMS = {'false_rows': ('TFT', 'TFF')}
ANSWER = (3,)
VARIANTS = [{'false_rows': ('FTF',)}, {'false_rows': ('TTT', 'TFT')}, {'false_rows': ('TFT',)}]


def solve(false_rows):
    imp = lambda a, b: (not a) or b
    forms = (lambda p, q, r: imp(q, p) or (q and r), lambda p, q, r: imp(imp(q, p), imp(p, not r)),
             lambda p, q, r: imp(p and not q, q and r), lambda p, q, r: imp(p and not q, imp(p, not r)))
    rows = list(product('TF', repeat=3))
    return tuple(i for i, f in enumerate(forms, 1)
                 if all(bool(f(*(v == 'T' for v in row))) != (''.join(row) in false_rows) for row in rows))


def check(false_rows):
    # a → b is 1 + a + ab and a ∨ b is a + b + ab, modulo 2
    imp = lambda a, b: (1 + a + a * b) % 2
    out = []
    for i in range(1, 5):
        rows = []
        for p, q, r in product((1, 0), repeat=3):
            left = p * (1 - q)
            u, v = imp(q, p), q * r
            value = {1: (u + v + u * v) % 2, 2: imp(u, imp(p, 1 - r)), 3: imp(left, v), 4: imp(left, imp(p, 1 - r))}[i]
            if not value:
                rows.append(''.join('FT'[t] for t in (p, q, r)))
        if sorted(rows) == sorted(false_rows):
            out.append(i)
    return tuple(out)
