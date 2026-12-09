"""ข้อ 1.12 — the half-circle box squares ½ to ¼; the square box gives 4·¾ − 5·⅕ = 2; the pentagon 4·¼ + 2 = 3; squaring gives 9.

The answer is the output. ``check`` wires the boxes as functions."""

from fractions import Fraction

PARAMS = {'x': (1, 2), 'a': (3, 4), 'b': (1, 5)}
ANSWER = 9
VARIANTS = [{'x': (1, 1)}, {'a': (5, 4)}, {'x': (3, 2), 'b': (2, 5)}]


def solve(x=(1, 2), a=(3, 4), b=(1, 5)):
    x2 = Fraction(*x) ** 2
    r = 4 * Fraction(*a) - 5 * Fraction(*b)
    v = (4 * x2 + r) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(x=(1, 2), a=(3, 4), b=(1, 5)):
    half = lambda A: A * A
    pent = lambda A, B: 4 * A + B
    sq = lambda A, B: 4 * A - 5 * B
    v = half(pent(half(x[0] / x[1]), sq(a[0] / a[1], b[0] / b[1])))
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
