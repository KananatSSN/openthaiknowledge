"""ข้อ 10 — f′ has the sign of (1 − 3x) over x^(2/3)(1 − x)^(1/3): it changes at 1/3 and at the point 1, but not at 0.

``p`` and ``q`` are the 1 and 2 over 3. ``check`` looks for turning points on a grid and narrows them."""
from fractions import Fraction

PARAMS = {'p': 1, 'q': 2}
ANSWER = (Fraction(1, 3), 1)
TOL = 1e-6
VARIANTS = [{'p': 2, 'q': 1}, {'q': 1}, {'p': 2}]


def solve(p, q):
    return tuple(sorted([Fraction(p, p + q)] + [x for x, k in ((0, p), (1, q)) if k % 2 == 0]))


def check(p, q):
    def f(x):
        a, b = abs(x) ** (p / 3), abs(1 - x) ** (q / 3)
        return (-a if x < 0 and p % 2 else a) * (-b if x > 1 and q % 2 else b)
    X = [-2.0037 + k / 100 for k in range(500)]
    out = []
    for a, b, c in zip(X, X[1:], X[2:]):
        s = 1 if f(b) > max(f(a), f(c)) else -1 if f(b) < min(f(a), f(c)) else 0
        if s:
            for _ in range(80):
                u, v = a + (c - a) / 3, c - (c - a) / 3
                a, c = (u, c) if s * f(u) < s * f(v) else (a, v)
            out.append(a)
    return tuple(out)
