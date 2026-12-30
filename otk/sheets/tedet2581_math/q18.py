"""ข้อ 18 — The middle way times 3 is the area: 198π/3 = 66π. The answer is the option number.

``check`` finds the radius by trying; s is the 198."""
from fractions import Fraction

PARAMS = {'s': 198}
ANSWER = 4
VARIANTS = [{'s': 189}]


def solve(s=198):
    return (Fraction(63, 2), Fraction(69, 2), 63, 66, 69).index(Fraction(s, 3)) + 1


def check(s=198):
    r = next(Fraction(i, 4) for i in range(1, 1000) if (Fraction(i, 4) + 3) ** 2 - Fraction(i, 4) ** 2 == s)
    return (Fraction(63, 2), Fraction(69, 2), 63, 66, 69).index(2 * (r + Fraction(3, 2))) + 1

