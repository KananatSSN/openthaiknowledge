"""ข้อ 24 — h′(x) = f′(x²)·2x = (2x² + 1)·2x = 4x³ + 2x.

f′(x) = px + q; the answer is the coefficients of x³ and x.
``check`` integrates f′, substitutes x² and differentiates the polynomial."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 1}
ANSWER = (4, 2)
VARIANTS = [{'p': 6}, {'p': -3, 'q': 5}, {'q': 0}]


def solve(p=2, q=1):
    return (2 * p, 2 * q)


def check(p=2, q=1):
    f = [0, Fraction(q), Fraction(p, 2)]         # coefficients of 1, x, x²
    h = [0] * 5
    for i, c in enumerate(f):
        h[2 * i] = c
    d = [i * c for i, c in enumerate(h)][1:]
    assert d[0] == d[2] == 0
    return (d[3], d[1])
