"""ข้อ 5 — f(x) = |x| − x and g(x) = |x| + x are never negative, so f ∘ g = 0; both sides of ก and ค are 0 and both
sides of ข are f. All three hold.

The functions are |x| − px and |x| + px. ``solve`` uses f(tx) = t f(x) for t > 0, so ±1 decide; ``check`` tests a grid."""
from fractions import Fraction

PARAMS = {'p': 1}
ANSWER = 'กขค'
VARIANTS = [{'p': 2}, {'p': 0}, {'p': Fraction(1, 2)}, {'p': -1}]


def solve(p):
    f, g = (lambda x: abs(x) - p * x), (lambda x: abs(x) + p * x)
    a = all(g(f(g(x))) == f(g(g(x))) for x in (1, -1))
    b = all(g(f(x)) - f(x) == f(g(x)) + f(x) for x in (1, -1))
    c = all(f(f(g(x))) == 0 == f(x) * g(x) for x in (1, -1))        # degree 1 against degree 2
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t)


def check(p):
    f, g = (lambda x: abs(x) - p * x), (lambda x: abs(x) + p * x)
    xs = [Fraction(i, 3) for i in range(-30, 31)]
    a = all(g(f(g(x))) == f(g(g(x))) for x in xs)
    b = all(g(f(x)) - f(x) == f(g(x)) + f(x) for x in xs)
    c = all(f(f(g(x))) == f(x) * g(x) for x in xs)
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t)
