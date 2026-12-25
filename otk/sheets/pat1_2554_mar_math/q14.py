"""ข้อ 14 — the roots 1 ± i give x² − 2x + 2, and P = (x² − 2x + 2)(x − 1): a = −3, b = −2, a² + b² = 13.

4 is ``m``. ``check`` puts 1 − i into P."""
from fractions import Fraction

PARAMS = {'m': 4}
ANSWER = 13
VARIANTS = [{'m': 2}, {'m': 0}, {'m': 6}]


def solve(m):
    c = Fraction(2 - m, 2)                                # the third factor is x + c
    return (c - 2) ** 2 + (2 * c) ** 2


def check(m):
    z = 1 - 1j
    part = lambda a, b: z ** 3 + a * z ** 2 + m * z + b
    out = [a * a + b * b for a in range(-30, 31) for b in range(-30, 31) if part(a, b) == 0]
    return out[0] if len(out) == 1 else None
