"""ข้อ 43 — Sxy = 10, Sxx = 5, Syy = 21: y = 2x + 0.5, and x = 2.5 + (10/21)·4.5 = 4.64. (4.75 comes from turning y = 2x + 0.5 round.)

``check`` finds both lines by least squares over small changes."""
from fractions import Fraction as F

PARAMS = {'claim': F(19, 4)}
ANSWER = '(2)'
VARIANTS = [{'claim': F(65, 14)}]


def solve(claim=F(19, 4)):
    return '(1), (2)' if claim == F(5, 2) + F(10, 21) * F(9, 2) else '(2)'


def check(claim=F(19, 4)):
    X, Y = (1, 2, 3, 4), (2, 5, 7, 8)

    def line(u, v):
        n, su, sv, uu, uv = 4, sum(u), sum(v), sum(a * a for a in u), sum(a * b for a, b in zip(u, v))
        d = n * uu - su * su
        a, b = F(sv * uu - su * uv, d), F(n * uv - su * sv, d)

        def err(p, q):
            return sum((w - p - q * t) ** 2 for t, w in zip(u, v))
        h = F(1, 100)
        return (a, b) if all(err(a + s * h, b + t * h) >= err(a, b) for s in (-1, 0, 1) for t in (-1, 0, 1)) else None
    a, b = line(Y, X)
    t = (a + 10 * b == claim, line(X, Y) == (F(1, 2), 2))
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v)
