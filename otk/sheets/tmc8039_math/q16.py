"""ข้อ 16 — CE² + CD² = (5/9)AB² for thirds of the hypotenuse, so AB² = 9 · 290/5 = 9 · 58 and AB = 3√58.

``check`` finds the legs; ce is the 13 and the answer is AB²."""
from fractions import Fraction

PARAMS = {'ce': 13}
ANSWER = 522
VARIANTS = [{'ce': 12}]


def solve(ce=13):
    return Fraction(9 * (ce * ce + 121), 5)


def check(ce=13):
    # C(0, 0), A(a, 0), B(0, b): E(2a/3, b/3) and D(a/3, 2b/3); solve for a² and b²
    # 4u + v = 9ce², u + 4v = 9 · 121
    p, q = 9 * ce * ce, 9 * 121
    u, v = Fraction(4 * p - q, 15), Fraction(4 * q - p, 15)
    assert u > 0 and v > 0
    return u + v

