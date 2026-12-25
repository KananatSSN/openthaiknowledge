"""ข้อ 10 — g(x) = x² − 1 and f(t) = t + 2 for t ≥ −1. ก: (x + 2)² − 1 = x² + 1 at x = −½, so the set is not empty.
ข: (x + 2)² ≥ 0. ค: x² + x + 1 is ¾ at x = −½. Only ข is right.

(f ∘ g)(x) = x² + q. ``check`` tests a grid of eighths."""
from fractions import Fraction

PARAMS = {'q': 1}
ANSWER = 'ข'
VARIANTS = [{'q': 3}, {'q': 2}, {'q': 0}]


def solve(q):
    a = Fraction(-q, 2) < -1                             # f(t) = t + 1 + q; the two sides meet at x = −q/2
    c = Fraction(-1, 4) + q >= 1                         # least value of x² + x + q, at x = −½
    return ('ก' if a else '') + 'ข' + ('ค' if c else '')


def check(q):
    g = lambda x: (x - 1) * (2 + (x - 1))                # g(1 + x) = x(2 + x)
    f = lambda t: (t + 1) + q                            # with t = g(x), x² = t + 1
    xs = [Fraction(k, 8) for k in range(-8, 200)]
    wide = [Fraction(k, 8) for k in range(-200, 200)]
    assert all(f(g(x)) == x * x + q for x in wide)
    a = not any(g(f(x)) == f(g(x)) for x in xs)          # g ∘ f needs x in the domain of f
    b = all(g(f(x)) + 1 >= 0 for x in xs)
    c = all(f(x) + g(x) >= 1 for x in xs)
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t)
