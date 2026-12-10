"""ข้อ 7 — 6 ⊕ 2 = 3 + 10 = 13 and 13 ⊕ 2.5 = 6.5 + 12.5 = 19.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': 6, 'b': 2, 'c': (5, 2)}
ANSWER = 19
VARIANTS = [{'a': 8}, {'b': 3}, {'c': (3, 2)}]


def solve(a=6, b=2, c=(5, 2)):
    op = lambda A, B: Fraction(1, 2) * A + B * 5
    v = op(op(Fraction(a), Fraction(b)), Fraction(*c))
    return int(v) if v.denominator == 1 else float(v)


def check(a=6, b=2, c=(5, 2)):
    op = lambda A, B: 0.5 * A + B / 0.2
    v = op(op(a, b), c[0] / c[1])
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
