"""ข้อ 5 — With p, r true and q false, q → r is true like p, so p ↔ (q → r) is true; the others are false.

The answer lists the true options. ``check`` uses 0 and 1."""

PARAMS = {'p': True, 'q': False, 'r': True}
ANSWER = 'p ↔ (q → r)'
VARIANTS = [{'q': True}, {'r': False}, {'p': False, 'q': True, 'r': False}]


def solve(p=True, q=False, r=True):
    value = {'p ∧ (q ∨ ∼r)': p and (q or not r), 'p ↔ (q → r)': p == (not q or r), '(∼p ∨ q) ∧ r': (not p or q) and r,
             'p → (q ↔ r)': not p or q == r, '(p ↔ q) ∨ ∼r': p == q or not r}
    return ', '.join(o for o, v in value.items() if v)


def check(p=True, q=False, r=True):
    p, q, r = int(p), int(q), int(r)
    value = {'p ∧ (q ∨ ∼r)': min(p, max(q, 1 - r)), 'p ↔ (q → r)': 1 - abs(p - int(q <= r)),
             '(∼p ∨ q) ∧ r': min(int(p <= q), r), 'p → (q ↔ r)': int(p <= 1 - abs(q - r)),
             '(p ↔ q) ∨ ∼r': max(1 - abs(p - q), 1 - r)}
    return ', '.join(o for o, v in value.items() if v)
