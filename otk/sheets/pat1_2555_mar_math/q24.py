"""ข้อ 24 — (aᵇ)ᶜ = a^(bc): choice 2. The others fail, for example at a = b = 2, c = 3.

``op`` names the operation: 'pow' is aᵇ; 'mul' and 'first' (a ∗ b = a) are other ones. The answer lists the choices true for all
positive numbers. ``check`` tries small numbers."""
from fractions import Fraction

PARAMS = {'op': 'pow'}
ANSWER = (2,)
VARIANTS = [{'op': 'mul'}, {'op': 'first'}, {'op': 'half'}]


def solve(op):
    # pow: a^(bc) only; mul: a(bc), (ac)b, a(bc), (a + b)c are all equal in pairs; first: each side is a, a + b;
    # half (a ∗ b = ab/2): 1 and 3 agree (abc/4), 2 gives abc/4 against abc/2, 4 is distributive
    return {'pow': (2,), 'mul': (1, 2, 3, 4), 'first': (1, 2, 3, 4), 'half': (1, 3, 4)}[op]


def check(op):
    f = {'pow': lambda a, b: a ** b, 'mul': lambda a, b: a * b, 'first': lambda a, b: a,
         'half': lambda a, b: Fraction(a * b) / 2}[op]
    R = range(1, 5)
    rows = (lambda a, b, c: f(a, f(b, c)) == f(f(a, c), b), lambda a, b, c: f(f(a, b), c) == f(a, b * c),
            lambda a, b, c: f(a, f(b, c)) == f(f(a, b), c), lambda a, b, c: f(a + b, c) == f(a, c) + f(b, c))
    return tuple(i for i, g in enumerate(rows, 1) if all(g(a, b, c) for a in R for b in R for c in R))
