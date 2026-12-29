"""ข้อ 4 — With p true and q false, ∼p ∨ q is false like q, so q ↔ (∼p ∨ q) is true; the other four are false.

The parameters are the truth values; the answer lists the true options. ``check`` uses 0 and 1."""

PARAMS = {'p': True, 'q': False}
ANSWER = 'q ↔ (∼p ∨ q)'
VARIANTS = [{'q': True}, {'p': False}, {'p': False, 'q': True}]


def solve(p=True, q=False):
    values = {'p ↔ (p → q)': p == (not p or q), 'p ↔ (p ∧ q)': p == (p and q), 'p ↔ (∼p ∧ q)': p == (not p and q),
              'q ↔ (∼p ∨ q)': q == (not p or q), 'q ↔ (p ∨ ∼q)': q == (p or not q)}
    return ', '.join(o for o, v in values.items() if v)


def check(p=True, q=False):
    p, q = int(p), int(q)
    right = {'p ↔ (p → q)': (p, 1 - p + p * q), 'p ↔ (p ∧ q)': (p, p * q), 'p ↔ (∼p ∧ q)': (p, (1 - p) * q),
             'q ↔ (∼p ∨ q)': (q, 1 - p + p * q), 'q ↔ (p ∨ ∼q)': (q, 1 - q + p * q)}
    return ', '.join(o for o, (a, b) in right.items() if a == b)
