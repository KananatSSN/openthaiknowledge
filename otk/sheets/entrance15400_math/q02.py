"""ข้อ 2 — 1 is ∃x[x² + 1 > 0], which is true, so it is a proposition. (p ∨ q) → r is (p → r) ∧ (q → r); 3 is false and 4 is true.

``check`` finds the truth values."""
from itertools import product

PARAMS = {'joint': 'or'}                        # (p → r) ∨ (q → r), or ∧
ANSWER = '1'
VARIANTS = [{'joint': 'and'}]


def solve(joint='or'):
    return '1' if joint == 'or' else '1, 2'


def check(joint='or'):
    B = (True, False)

    def imp(a, b):
        return not a or b
    X = range(-5, 6)
    one = any(x * x + 1 > 0 for x in X) in B    # it has a truth value
    two = all(imp(p or q, r) == ((imp(p, r) or imp(q, r)) if joint == 'or' else (imp(p, r) and imp(q, r))) for p, q, r in product(B, repeat=3))
    three = all(x + 3 == 2 for x in X)
    four = not all(imp(all(v), any(v)) for v in product(B, repeat=3))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
