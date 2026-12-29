"""ข้อ 4 — The premise is always true, so y and z are both false; ~(x ∧ y) → z is then false, like x ∧ ~x.

``check`` tries every case that fits."""
from itertools import product

PARAMS = {'joint': 'or'}                        # (~x ∨ x) → (y ∨ z), or (y ∧ z)
ANSWER = '4'
VARIANTS = [{'joint': 'and'}]


def solve(joint='or'):
    return '4' if joint == 'or' else 'ไม่มี'


def check(joint='or'):
    def imp(a, b):
        return not a or b
    cases = [(x, y, z) for x, y, z in product((True, False), repeat=3) if not ((y or z) if joint == 'or' else (y and z))]
    rules = (lambda x, y, z: imp(x or z, y), lambda x, y, z: imp(imp(x, z) and not y, x),
             lambda x, y, z: imp(not (x or y), x and not y), lambda x, y, z: imp(not (x and y), z))
    return ', '.join(str(i) for i, f in enumerate(rules, 1) if not any(f(*v) for v in cases)) or 'ไม่มี'
