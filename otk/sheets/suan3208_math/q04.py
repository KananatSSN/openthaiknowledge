"""ข้อ 4 — 2 * 4 = 5, 6 ⊗ 8 = 10, 5 ⊗ 10 = 10, so (5 ⊗ 10) * 10 = 10 * 10 = 97.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': 2, 'b': 4, 'c': 6, 'd': 8, 'e': 5, 'f': 10}
ANSWER = 97
VARIANTS = [{'a': 3}, {'c': 4}, {'e': 7, 'f': 2}]


def solve(a=2, b=4, c=6, d=8, e=5, f=10):
    ot = lambda x, y: Fraction(2 * x + y, 2)
    st = lambda x, y: x * y - 3
    v = st(ot(st(a, b), ot(c, d)), ot(e, f))
    return int(v) if v.denominator == 1 else float(v)


def check(a=2, b=4, c=6, d=8, e=5, f=10):
    ot = lambda x, y: x + y / 2
    st = lambda x, y: x * y - 3
    v = st(ot(st(a, b), ot(c, d)), ot(e, f))
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
