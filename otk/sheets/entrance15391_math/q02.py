"""ข้อ 2 — ~q → ~p is p → q, and ~q ∨ p is q → p; options 3 and 4 are both p ∧ ~q, option 1 is q ∧ ~p.

``check`` compares truth tables."""
PARAMS = {'target': 'p ↔ q'}
ANSWER = '2'
VARIANTS = [{'target': 'q ∧ ~p'}, {'target': 'p ∧ ~q'}]


def solve(target='p ↔ q'):
    return {'p ↔ q': '2', 'q ∧ ~p': '1', 'p ∧ ~q': '3, 4'}[target]


def check(target='p ↔ q'):
    def imp(a, b):
        return not a or b
    T = {'p ↔ q': lambda p, q: p == q, 'q ∧ ~p': lambda p, q: q and not p, 'p ∧ ~q': lambda p, q: p and not q}[target]
    opts = (lambda p, q: imp(p, q) and q and not p, lambda p, q: imp(not q, not p) and (not q or p),
         lambda p, q: p and not q and imp(q, p), lambda p, q: p and not q and imp(not p, not q))
    B = (True, False)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(bool(o(p, q)) == bool(T(p, q)) for p in B for q in B))
