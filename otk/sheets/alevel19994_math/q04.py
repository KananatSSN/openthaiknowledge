"""ข้อ 4 — p → (q → p) is false only if p is true and q → p false, which cannot happen; the others have a false case.

TCAS gave free marks for this item, although as printed exactly one option is a tautology.
``inner`` is the arrow inside the brackets. ``check`` uses bit masks."""
from itertools import product

PARAMS = {'inner': '→'}
ANSWER = 'p → (q → p)'
VARIANTS = [{'inner': '∨'}, {'inner': '∧'}]


def solve(inner='→'):
    op = {'→': lambda a, b: not a or b, '∨': lambda a, b: a or b, '∧': lambda a, b: a and b}[inner]
    options = {f'p → (q {inner} p)': lambda p, q: not p or op(q, p), f'p → (p {inner} q)': lambda p, q: not p or op(p, q),
               f'(p {inner} q) → p': lambda p, q: not op(p, q) or p, f'(q {inner} p) → p': lambda p, q: not op(q, p) or p,
               f'(p {inner} p) → q': lambda p, q: not op(p, p) or q}
    return ', '.join(o for o, f in options.items() if all(f(p, q) for p, q in product((True, False), repeat=2)))


def check(inner='→'):
    p, q, T = 0b1100, 0b1010, 0b1111

    def imp(a, b):
        return (a ^ T) | b

    def op(a, b):
        return {'→': imp(a, b), '∨': a | b, '∧': a & b}[inner]
    options = {f'p → (q {inner} p)': imp(p, op(q, p)), f'p → (p {inner} q)': imp(p, op(p, q)),
               f'(p {inner} q) → p': imp(op(p, q), p), f'(q {inner} p) → p': imp(op(q, p), p),
               f'(p {inner} p) → q': imp(op(p, p), q)}
    return ', '.join(o for o, m in options.items() if m == T)
