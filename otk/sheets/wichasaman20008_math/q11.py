"""ข้อ 11 — P − 1 vanishes at 1, 2, 3, so P = k(x − 1)(x − 2)(x − 3) + 1; P(4) = 6k + 1 = 0 gives k = −1/6 and
P(5) = −24/6 + 1 = −3.

Common remainder r, a root z, evaluation point x. ``check`` solves the 4 × 4 system for P's coefficients."""
from fractions import Fraction

PARAMS = {'r': 1, 'z': 4, 'x': 5}
ANSWER = -3
VARIANTS = [{'r': 2}, {'z': 0}, {'x': 6}]


def solve(r=1, z=4, x=5):
    base = lambda t: (t - 1) * (t - 2) * (t - 3)
    if base(z) == 0:
        return None
    k = Fraction(-r, base(z))
    return k * base(x) + r


def check(r=1, z=4, x=5):
    rows = [[Fraction(t) ** e for e in (3, 2, 1, 0)] + [Fraction(v)] for t, v in ((1, r), (2, r), (3, r), (z, 0))]
    n = 4
    for i in range(n):
        p = next(j for j in range(i, n) if rows[j][i] != 0)
        rows[i], rows[p] = rows[p], rows[i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for j in range(n):
            if j != i:
                rows[j] = [a - rows[j][i] * b for a, b in zip(rows[j], rows[i])]
    coef = [rows[i][n] for i in range(n)]
    return sum(cf * Fraction(x) ** e for cf, e in zip(coef, (3, 2, 1, 0)))
