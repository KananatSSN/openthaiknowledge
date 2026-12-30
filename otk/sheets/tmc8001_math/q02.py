"""ข้อ 2 — t → (m ∨ c) is ~t ∨ m ∨ c, the same as (t → m) ∨ (t → c).

``check`` compares truth tables; both = True starts from t → (m ∧ ~c)."""
from itertools import product

PARAMS = {'both': False}
ANSWER = '(t → m) ∨ (t → c)'
VARIANTS = [{'both': True}]


def solve(both=False):
    return '(t → m) ∧ (t → ~c)' if both else '(t → m) ∨ (t → c)'


def check(both=False):
    options = {'(t → ~m) ∧ (t → c)': lambda t, m, c: (not t or not m) and (not t or c),
               '(t → m) ∨ (t → c)': lambda t, m, c: (not t or m) or (not t or c),
               '(t → m) ∧ (t → ~c)': lambda t, m, c: (not t or m) and (not t or not c),
               '(t ∨ m) → c': lambda t, m, c: not (t or m) or c}
    cases = list(product((True, False), repeat=3))
    first = [not t or (m and not c if both else m or c) for t, m, c in cases]
    return ', '.join(k for k, f in options.items() if [f(*v) for v in cases] == first)
