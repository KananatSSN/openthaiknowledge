"""ข้อ 34 — 3x³ − x² − 3x + 1 = (3x − 1)(x − 1)(x + 1), so 3x + 1 is not a factor.

The cubic is (kx − 1)(x² − 1). ``solve`` uses the factor theorem, ``check`` long division."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = '3x + 1'
VARIANTS = [{'k': 2}, {'k': 5}, {'k': 7}]


def solve(k=3):
    zeros = {'x + 1': Fraction(-1), 'x − 1': Fraction(1), f'{k}x + 1': Fraction(-1, k), f'{k}x − 1': Fraction(1, k)}
    return ', '.join(f for f, r in zeros.items() if k * r ** 3 - r * r - k * r + 1 != 0)


def check(k=3):
    factors = {'x + 1': (1, 1), 'x − 1': (1, -1), f'{k}x + 1': (k, 1), f'{k}x − 1': (k, -1)}
    out = []
    for name, (p, q) in factors.items():
        rest = [Fraction(c) for c in (k, -1, -k, 1)]
        for i in range(3):
            step = rest[i] / p
            rest[i + 1] -= step * q
        if rest[3]:
            out.append(name)
    return ', '.join(out)
