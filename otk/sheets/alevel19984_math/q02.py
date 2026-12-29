"""ข้อ 2 — Options 1, 2, 3 and 5 are always false; (p ∨ r) ∧ (q ∨ ∼r) is true in some rows and false in others.

``main`` is the connective between the brackets of options 2, 4 and 5. The answer lists the options that vary.
``check`` uses bit masks."""
from itertools import product

PARAMS = {'main': '∧'}
ANSWER = '(p ∨ r) ∧ (q ∨ ∼r)'
VARIANTS = [{'main': '∨'}, {'main': '→'}, {'main': '↔'}]


def solve(main='∧'):
    join = {'∧': lambda a, b: a and b, '∨': lambda a, b: a or b,
            '→': lambda a, b: not a or b, '↔': lambda a, b: a == b}[main]
    options = {
        '(p ∨ ∼p) → (r ∧ ∼r)': lambda p, q, r: not (p or not p) or (r and not r),
        f'(∼p ∧ q) {main} (p ∧ r)': lambda p, q, r: join(not p and q, p and r),
        '(q → r) ↔ (q ∧ ∼r)': lambda p, q, r: (not q or r) == (q and not r),
        f'(p ∨ r) {main} (q ∨ ∼r)': lambda p, q, r: join(p or r, q or not r),
        f'(p ∧ q) {main} (∼p ∨ ∼q)': lambda p, q, r: join(p and q, not p or not q),
    }
    return ', '.join(o for o, f in options.items()
                     if len({bool(f(*v)) for v in product((True, False), repeat=3)}) == 2)


def check(main='∧'):
    p, q, r, T = 0b11110000, 0b11001100, 0b10101010, 0b11111111

    def n(a):
        return a ^ T
    join = {'∧': lambda a, b: a & b, '∨': lambda a, b: a | b,
            '→': lambda a, b: n(a) | b, '↔': lambda a, b: n(a ^ b)}[main]
    masks = {
        '(p ∨ ∼p) → (r ∧ ∼r)': n(p | n(p)) | (r & n(r)),
        f'(∼p ∧ q) {main} (p ∧ r)': join(n(p) & q, p & r),
        '(q → r) ↔ (q ∧ ∼r)': n((n(q) | r) ^ (q & n(r))),
        f'(p ∨ r) {main} (q ∨ ∼r)': join(p | r, q | n(r)),
        f'(p ∧ q) {main} (∼p ∨ ∼q)': join(p & q, n(p) | n(q)),
    }
    return ', '.join(o for o, m in masks.items() if m not in (0, T))
