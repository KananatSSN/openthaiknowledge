"""ข้อ 2 — Options 2, 3 and 4 are always true and option 5 is always false; (p ∨ q) → q fails when p is true and q false.

``q`` fixes the truth value of q when it is not None. The answer lists the options with more than one value.
``check`` works with 0 and 1."""
from itertools import product

PARAMS = {'q': None}
ANSWER = '1'
VARIANTS = [{'q': True}, {'q': False}]


def solve(q=None):
    if q:
        return 'ไม่มี'                       # (p ∨ q) → q is then always true
    return '1'                              # with q false it is ∼p


def check(q=None):
    rows = [(a, b) for a, b in product((0, 1), repeat=2) if q is None or b == int(q)]
    forms = (lambda a, b: max(a, b) <= b, lambda a, b: min(1 - a, b) <= b, lambda a, b: min(1 - b, b) <= a,
             lambda a, b: max(a, int(a <= b)) == 1, lambda a, b: max(a, b) == min(1 - a, 1 - b))
    return ', '.join(str(i) for i, f in enumerate(forms, 1) if len({f(a, b) for a, b in rows}) > 1) or 'ไม่มี'
