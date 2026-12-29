"""ข้อ 3 — p ∨ q is false, so both are false: ก and ข are false and p ↔ q is true.

``given`` is the connective of the false statement. The answer lists what must be true.
``check`` uses 0 and 1."""
from itertools import product

PARAMS = {'given': '∨'}
ANSWER = 'ค'
VARIANTS = [{'given': '→'}, {'given': '←'}]


def solve(given='∨'):
    p, q = {'∨': (False, False), '→': (True, False), '←': (False, True)}[given]     # the only false case
    return ', '.join(k for k, t in (('ก', p and not q), ('ข', p or q), ('ค', p == q)) if t)


def check(given='∨'):
    value = {'∨': lambda p, q: p + q - p * q, '→': lambda p, q: 1 - p + p * q, '←': lambda p, q: 1 - q + p * q}[given]
    rows = [(p, q) for p, q in product((0, 1), repeat=2) if value(p, q) == 0]
    parts = (('ก', lambda p, q: p * (1 - q)), ('ข', lambda p, q: p + q - p * q), ('ค', lambda p, q: 1 - (p - q) ** 2))
    return ', '.join(k for k, f in parts if all(f(*row) for row in rows))
