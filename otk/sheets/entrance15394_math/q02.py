"""ข้อ 2 — ~p → (q → p) is p ∨ ~q but ~q → p is p ∨ q; the other pairs match.

``check`` compares truth tables."""
PARAMS = {'third': '~q → p'}                    # the second member of pair 3
ANSWER = '3'
VARIANTS = [{'third': 'q → p'}]


def solve(third='~q → p'):
    return '3' if third == '~q → p' else 'ไม่มี'


def check(third='~q → p'):
    def imp(a, b):
        return not a or b
    pairs = ((lambda p, q: p or q, lambda p, q: not (not p and not q)),
             (lambda p, q: not (p and not q), lambda p, q: imp(not q, not p)),
             (lambda p, q: imp(not p, imp(q, p)), lambda p, q: imp(not q if third == '~q → p' else q, p)),
             (lambda p, q: (not p) == q, lambda p, q: imp(not p, q) and imp(q, not p)))
    B = [(p, q) for p in (True, False) for q in (True, False)]
    return ', '.join(str(i) for i, (f, g) in enumerate(pairs, 1) if any(bool(f(*b)) != bool(g(*b)) for b in B)) or 'ไม่มี'
