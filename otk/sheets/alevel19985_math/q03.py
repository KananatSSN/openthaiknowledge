"""ข้อ 3 — With p, q true every premise holds but (p ∨ r) → ∼q is false; the other four conclusions always follow.

``sign`` is the ∼ in the first premise. The answer lists the conclusions that do not follow.
``check`` uses bit masks."""
from itertools import product

PARAMS = {'sign': True, 'third': '∨'}
ANSWER = '(p ∨ r) → ∼q'
VARIANTS = [{'sign': False}, {'third': '∧'}, {'sign': False, 'third': '∧'}]


def solve(sign=True, third='∨'):
    rows = [(p, q, r) for p, q, r in product((True, False), repeat=3)
            if (p or q != sign) and (not r or p or q)
            and (not p or ((q or r) if third == '∨' else (q and r)))]
    ends = {'q → p': lambda p, q, r: not q or p, 'r → p': lambda p, q, r: not r or p,
            '∼r → (p → q)': lambda p, q, r: r or not p or q, '(q ∨ r) → p': lambda p, q, r: not (q or r) or p,
            '(p ∨ r) → ∼q': lambda p, q, r: not (p or r) or not q}
    return ', '.join(e for e, f in ends.items() if not all(f(*row) for row in rows))


def check(sign=True, third='∨'):
    p, q, r, T = 0b11110000, 0b11001100, 0b10101010, 0b11111111

    def n(a):
        return a ^ T
    given = (p | (n(q) if sign else q)) & (n(r) | p | q) & (n(p) | ((q | r) if third == '∨' else (q & r)))
    ends = {'q → p': n(q) | p, 'r → p': n(r) | p, '∼r → (p → q)': r | n(p) | q,
            '(q ∨ r) → p': n(q | r) | p, '(p ∨ r) → ∼q': n(p | r) | n(q)}
    return ', '.join(e for e, m in ends.items() if given & n(m))
