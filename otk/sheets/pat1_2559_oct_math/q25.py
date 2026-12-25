"""ข้อ 25 — aₙ = 2ⁿ⁺¹ − 3, so the quotient tends to 2ⁿ⁺¹/2ⁿ⁺² = 1/2.

The rule is aₙ = r aₙ₋₁ + c. ``check`` runs the recursion for 200 terms."""
from fractions import Fraction

PARAMS = {'a1': 1, 'r': 2, 'c': 3}
ANSWER = Fraction(1, 2)
VARIANTS = [{'r': 3}, {'a1': 5, 'r': 4, 'c': -1}, {'r': 5, 'c': 2}]


def solve(a1, r, c):
    assert a1 * (r - 1) + c != 0
    return Fraction(1, r * (r - 1))


def check(a1, r, c):
    a = [a1]
    for _ in range(201):
        a.append(r * a[-1] + c)
    return float(Fraction(a[-3], a[-1] - a[-2]))
