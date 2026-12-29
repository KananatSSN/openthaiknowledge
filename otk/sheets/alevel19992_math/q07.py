"""ข้อ 7 — m = 7 + 8(−2) = −9 and the fifth term of the geometric sequence is −9(2/3)⁴ = −16/9.

``check`` writes the terms one by one."""
from fractions import Fraction

PARAMS = {'second': 7, 'd': -2, 'r': (2, 3)}
ANSWER = Fraction(-16, 9)
VARIANTS = [{'second': 11}, {'d': -4}, {'r': (1, 2)}]


def solve(second=7, d=-2, r=(2, 3)):
    return (second + 8 * d) * Fraction(*r) ** 4


def check(second=7, d=-2, r=(2, 3)):
    a = second
    for _ in range(3, 11):
        a += d
    g = Fraction(a)
    for _ in range(2, 6):
        g = g * r[0] / r[1]
    return g
