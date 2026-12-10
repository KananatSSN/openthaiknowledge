"""ข้อ 9 — 1 + 1/(3 + 7/36) = 1 + 36/115 = 1 36/115 (option 2).

The answer is the value. ``terms`` are the continued fraction's whole parts. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'terms': (1, 3, 5, 7)}
ANSWER = 151 / 115
VARIANTS = [{'terms': (1, 2, 5, 7)}, {'terms': (2, 3, 5, 7)}, {'terms': (1, 3, 4, 9)}]
TOL = 1e-12


def solve(terms=(1, 3, 5, 7)):
    x = Fraction(terms[-1])
    for t in reversed(terms[:-1]):
        x = t + 1 / x
    return float(x)


def check(terms=(1, 3, 5, 7)):
    x = float(terms[-1])
    for t in reversed(terms[:-1]):
        x = t + 1 / x
    return x
