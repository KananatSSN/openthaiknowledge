"""ข้อ 43 — [(x ∧ ~y) → ~x] is false for x = T, y = F, the only case where x → y is false. In all the others the left side is true there.

``check`` goes through the truth tables."""
from itertools import product

PARAMS = {'joint': 'or'}                        # (x ∨ ~y) in statement 1, or (~x ∨ y)
ANSWER = '4'
VARIANTS = [{'joint': 'same'}]


def solve(joint='or'):
    return '4' if joint == 'or' else '1, 4'


def check(joint='or'):
    def imp(a, b):
        return not a or b
    left = (lambda x, y: (x or not y) if joint == 'or' else (not x or y), lambda x, y: imp(not x, not y), lambda x, y: not x or not y,
            lambda x, y: imp(x and not y, not x), lambda x, y: imp(x and not y, not y))
    return ', '.join(str(i) for i, f in enumerate(left, 1) if all(imp(f(x, y), imp(x, y)) for x, y in product((True, False), repeat=2)))
