"""ข้อ 13 — (1 + 3ᵃ) ÷ (3(3ᵃ + 1)/12) = 4 for every a ≠ 1.

The 12 is ``m``. ``check`` evaluates the printed expression at several a."""
from fractions import Fraction

PARAMS = {'m': 12}
ANSWER = 4
VARIANTS = [{'m': 6}, {'m': 15}, {'m': 7}]


def solve(m=12):
    return Fraction(m, 3)


def check(m=12):
    values = []
    for a in (0, 0.5, 2, -3):
        u = 1 / (1 - a)
        values.append((3 ** u + 3 ** (a + u)) / 3 ** u / ((3 ** (a + 1) + 3) / m))
    assert max(values) - min(values) < 1e-9
    return values[0]
