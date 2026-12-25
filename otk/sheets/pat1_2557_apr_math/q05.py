"""ข้อ 5 — with t = 4x + 7/x: 4/(t − 8) + 3/(t − 10) = 1, t = 9 (no real x) or 16, so x = ½ or 7/2. ½ is not in B and 7/2 is, so
A ∩ B has one member and 2 subsets: only ข.

The 4 of B is ``c`` and ``claim`` the 2. ``check`` scans the printed equation for its roots."""
from fractions import Fraction

PARAMS = {'c': 4, 'claim': 2}
ANSWER = 'ข'
VARIANTS = [{'c': Fraction(1, 2)}, {'c': Fraction(1, 2), 'claim': 4}, {'c': 100}]


def solve(c, claim):
    inside = [x for x in (Fraction(1, 2), Fraction(7, 2)) if abs(x * x - 2 * x) + x * x > c]
    return ('ก' if len(inside) == 2 else '') + ('ข' if 2 ** len(inside) == claim else '') or 'ไม่มี'


def check(c, claim):
    g = lambda x: 4 * x / (4 * x * x - 8 * x + 7) + 3 * x / (4 * x * x - 10 * x + 7) - 1
    xs = [-50 + k / 50 + 0.0007 for k in range(5000)]
    roots = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            roots.append(a)
    inside = [abs(x * x - 2 * x) + x * x > c for x in roots]
    return ('ก' if all(inside) else '') + ('ข' if 2 ** sum(inside) == claim else '') or 'ไม่มี'
