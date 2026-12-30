"""ข้อ 2 — b = 3, 3c − 6 = 3 and 12 − 3a = 6.

``check`` tries whole numbers with x = 2 and y = 3; e is the exponent 6 of y."""
from fractions import Fraction

PARAMS = {'e': 6}
ANSWER = 8
VARIANTS = [{'e': 3}]


def solve(e=6):
    b = 3
    return Fraction(12 - e, b) + b + Fraction(3 + 2 * b, 3)


def check(e=6):
    right = Fraction(-27, 2 ** 3 * 3 ** e)
    out = [a + b + c for a in range(1, 7) for b in range(1, 7) for c in range(1, 7) if Fraction((-3 * 2 ** 2 * 3 ** a) ** b, (2 ** c * 3 ** 4) ** 3) == right]
    return out[0] if len(out) == 1 else None

