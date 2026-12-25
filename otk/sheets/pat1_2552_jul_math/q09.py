"""ข้อ 9 — 4ab + 2b = 0 with b ≠ 0 gives a = −½ and a² = ¼, in (0, 0.5).

``m`` is the coefficient of x. ``check`` tries a in twelfths."""
from fractions import Fraction

PARAMS = {'m': 1}
ANSWER = Fraction(1, 4)
VARIANTS = [{'m': 2}, {'m': -3}, {'m': 0}]


def solve(m):
    return Fraction(m, 2) ** 2


def check(m):
    f = lambda x: x * x + m * x + 1
    out = [a * a for a in (Fraction(k, 12) for k in range(-60, 61)) if all(f(a + b) == f(a - b) for b in (1, -2, 5))]
    return out[0] if len(out) == 1 else None
