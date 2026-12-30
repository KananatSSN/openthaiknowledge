"""ข้อ 14 — f(g(x)) − g(f(x)) = ad + b − cb − d = f(d) − g(b).

``check`` compares the conditions on many whole numbers; same = False asks for f ∘ g = f."""
from itertools import product

PARAMS = {'same': True}
ANSWER = 'f(d) = g(b)'
VARIANTS = [{'same': False}]


def solve(same=True):
    return 'f(d) = g(b)' if same else 'ไม่มี'


def check(same=True):
    options = {'f(d) = g(b)': True, 'f(a) = g(c)': True, 'f(b) = g(d)': True, 'f(c) = g(a)': True}
    for a, b, c, d in product(range(-3, 4), repeat=4):
        def f(x, a=a, b=b):
            return a * x + b

        def g(x, c=c, d=d):
            return c * x + d
        equal = all(f(g(x)) == (g(f(x)) if same else f(x)) for x in (0, 1))
        for k, (u, v) in zip(options, ((d, b), (a, c), (b, d), (c, a))):
            options[k] = options[k] and (f(u) == g(v)) == equal
    return ', '.join(k for k, ok in options.items() if ok) or 'ไม่มี'
