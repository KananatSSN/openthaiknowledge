"""ข้อ 36 — the corners give |x| + 2y = 10 + x and x + |y| = 7 − y. x ≥ 0 would give y = 5, x = −3, so x < 0: y = x + 5 and
x + 2y = 7, x = −1, y = 4: 3.

10 and 7 are p (> 0) and q. ``check`` builds both matrices and finds x by bisection."""
from fractions import Fraction

PARAMS = {'p': 10, 'q': 7}
ANSWER = 3
TOL = 1e-6
VARIANTS = [{'q': 20}, {'p': 8, 'q': 2}, {'p': 6, 'q': -9}]


def solve(p, q):
    if q >= p:
        x, y = q - p, Fraction(p, 2)
    else:
        x = Fraction(q - p, 3)
        y = Fraction(p, 2) + x
        if y < 0:
            x, y = q, Fraction(p, 2) + q
    return x + y


def check(p, q):
    y_of = lambda x: (p + x - abs(x)) / 2
    lo, hi = -500.0, 500.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x + abs(y_of(x)) + y_of(x) < q else (lo, x)
    x, y = lo, y_of(lo)
    M, N = ((abs(x), 1), (2, x - abs(y))), ((y, 3), (-1, abs(y)))
    right = ((p + x, 0), (7, q - y))
    assert all(abs(M[i][j] + 2 * N[i][j] - right[j][i]) < 1e-6 for i in (0, 1) for j in (0, 1))
    return x + y
