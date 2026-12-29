"""ข้อ 3 — With p, q true and r false, (p ∨ q) → r is true → false, so it is the false one.

The answer lists the false options. ``check`` uses 0 and 1."""

PARAMS = {'p': True, 'q': True, 'r': False}
ANSWER = '(p ∨ q) → r'
VARIANTS = [{'q': False}, {'p': False, 'q': True}, {'r': True, 'q': False}]


def solve(p=True, q=True, r=False):
    value = {'p → (q ∨ r)': not p or q or r, 'p ∨ (q → r)': p or not q or r, '(p → q) ∨ r': not p or q or r,
             '(p ∨ q) → r': not (p or q) or r, '(p → q) ∨ (q → r)': not p or q or not q or r}
    return ', '.join(o for o, v in value.items() if not v) or 'ไม่มี'


def check(p=True, q=True, r=False):
    p, q, r = int(p), int(q), int(r)

    def imp(a, b):
        return int(a <= b)
    value = {'p → (q ∨ r)': imp(p, max(q, r)), 'p ∨ (q → r)': max(p, imp(q, r)), '(p → q) ∨ r': max(imp(p, q), r),
             '(p ∨ q) → r': imp(max(p, q), r), '(p → q) ∨ (q → r)': max(imp(p, q), imp(q, r))}
    return ', '.join(o for o, v in value.items() if v == 0) or 'ไม่มี'
