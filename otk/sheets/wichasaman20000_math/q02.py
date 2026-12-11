"""ข้อ 2 — ∛216 = 6 and ∛0.216 = 0.6, so the difference is 5.40.

The answer is ∛n − ∛(n/1000). ``solve`` takes the exact integer root; ``check`` uses floating cube roots."""

from fractions import Fraction

PARAMS = {'n': 216}
ANSWER = Fraction(27, 5)
VARIANTS = [{'n': 125}, {'n': 1728}, {'n': 8}]


def solve(n=216):
    r = round(n ** (1 / 3))
    assert r ** 3 == n
    return Fraction(r) - Fraction(r, 10)


def check(n=216):
    return n ** (1 / 3) - (n / 1000) ** (1 / 3)
