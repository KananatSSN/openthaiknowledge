"""ข้อ 2 — p is true and q ∧ r false, so x ∨ y is true; (x ∧ y) → p is then always true: option 4.

``check`` goes through the 32 rows; ``want`` is the value of the second statement."""
from itertools import product

PARAMS = {'want': True}
ANSWER = '4'
VARIANTS = [{'want': False}]


def solve(want=True):
    if want:
        return '4'
    # x and y are both false: x ∧ y is false and x ↔ (q ∧ r) is true, option 1 needs r ↔ q
    return '2, 3, 4'


def check(want=True):
    def implies(a, b):
        return not a or b
    options = {'1': lambda p, q, r, x, y: (p and r) == (y or q), '2': lambda p, q, r, x, y: implies(x and y, p and q),
               '3': lambda p, q, r, x, y: x == (q and r), '4': lambda p, q, r, x, y: implies(q or r, implies(x and y, p))}
    rows = [t for t in product((True, False), repeat=5)
            if not implies(t[0], t[1] and t[2]) and ((t[3] or t[4]) == (not t[1] or not t[2])) is want]
    return ', '.join(k for k, f in options.items() if all(f(*t) for t in rows))
