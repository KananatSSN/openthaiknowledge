"""ข้อ 27 — f(g(x)) = sin² x + 7. f and g are not one-to-one, and f + g has values only on [0, 2π].

``check`` tests numbers."""
from math import asin, pi, sin

PARAMS = {'all_x': True}                        # statement 5 is for every real x, or for 0 ≤ x ≤ 2π
ANSWER = '3'
VARIANTS = [{'all_x': False}]


def solve(all_x=True):
    return '3' if all_x else '3, 5'


def check(all_x=True):
    def f(x):
        return x * x + 7

    def g(x):
        return sin(x) if 0 <= x <= 2 * pi else None
    X = [k / 4 for k in range(26)]
    t = (all(abs(f(g(x)) - sin(x * x + 7)) < 1e-9 for x in X), all(abs((f(x) - 7) ** 0.5 - x) < 1e-9 for x in (-2, 1, 3)),
         all(abs(f(g(x)) - sin(x) ** 2 - 7) < 1e-9 for x in X), all(abs(asin(g(x)) - x) < 1e-9 for x in X),
         all(g(x) is not None for x in (X + [-1, 9] if all_x else X)))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
