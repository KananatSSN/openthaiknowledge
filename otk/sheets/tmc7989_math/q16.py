"""ข้อ 16 — TMC is similar to BMA with the ratio (1/2) : (√5/2), so its area is 1/4 · 1/5 = 1/20.

``check`` finds T with coordinates; m is the position of M on BC."""
from fractions import Fraction

PARAMS = {'m': Fraction(1, 2)}
ANSWER = Fraction(1, 20)
VARIANTS = [{'m': Fraction(1, 3)}]


def solve(m=Fraction(1, 2)):
    # triangle ABM has the area m/2 and the hypotenuse squared 1 + m²; MC = 1 − m
    return m / 2 * (1 - m) ** 2 / (1 + m * m)


def check(m=Fraction(1, 2)):
    # A(0, 0), B(1, 0), C(1, 1), M(1, m); T is the foot of C on the line AM
    t = (1 + m) / (1 + m * m)
    x = t                                                   # height of T over the side MC on x = 1
    return abs((x - 1) * (1 - m)) / 2

