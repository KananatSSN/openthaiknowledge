"""ข้อ 21 — ABD and EBD are congruent, so with the areas 2 and 9 the triangle CDE has 9 − 2 = 7 of the 11 parts: 7 : 11.

``check`` uses coordinates; r is the ratio 2/9."""
from fractions import Fraction

PARAMS = {'r': Fraction(2, 9)}
ANSWER = Fraction(7, 11)
VARIANTS = [{'r': Fraction(1, 2)}]


def solve(r=Fraction(2, 9)):
    return (1 - r) / (1 + r)


def check(r=Fraction(2, 9)):
    # A(0, 0), B(1, 0), C(0, c) with AB : BC = r; D(0, d) with AD : DC = r
    c2 = 1 / r ** 2 - 1                                     # c²
    share = r / (1 + r)                                     # AD = share · c
    # CE = CB − 1, and triangle CDE : triangle CAB = (CD · CE)/(CA · CB)
    cb = 1 / r
    assert c2 + 1 == cb * cb
    return (1 - share) * (cb - 1) / cb

