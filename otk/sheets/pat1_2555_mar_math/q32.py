"""ข้อ 32 — |z₁ + z₂|² + |z₁ − z₂|² = 2(|z₁|² + |z₂|²): (9 + 1)/2 = 5.

``plus`` and ``minus`` are the 3 and 1. ``check`` builds z₁ and z₂ at several angles."""
import cmath
from fractions import Fraction

PARAMS = {'plus': 3, 'minus': 1}
ANSWER = 5
VARIANTS = [{'plus': 4}, {'minus': 7}, {'plus': 2, 'minus': 2}]


def solve(plus, minus):
    return Fraction(plus ** 2 + minus ** 2, 2)


def check(plus, minus):
    values = []
    for t in range(6):
        s, d = plus, cmath.rect(minus, t)
        z, w = (s + d) / 2, (s - d) / 2
        values.append(abs(z) ** 2 + abs(w) ** 2)
    assert max(values) - min(values) < 1e-9
    return round(values[0], 9)
