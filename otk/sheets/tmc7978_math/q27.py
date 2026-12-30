"""ข้อ 27 — AB = √34, CT = 15/√34 and MT = √34/2 − 9/√34 = 8/√34, so the area is 60/34 = 30/17 and p + q = 47.

``check`` uses coordinates; ac and bc are the legs."""
from fractions import Fraction

PARAMS = {'ac': 3, 'bc': 5}
ANSWER = 47
VARIANTS = [{'ac': 3, 'bc': 4}]


def solve(ac=3, bc=5):
    # MT · CT/2 with the hypotenuse squared h
    h = ac * ac + bc * bc
    area = Fraction(abs(h - 2 * ac * ac), 2) * ac * bc / h / 2
    return area.numerator + area.denominator


def check(ac=3, bc=5):
    # C(0, 0), A(ac, 0), B(0, bc); T is the foot of C on AB
    h = ac * ac + bc * bc
    t = (Fraction(ac * bc * bc, h), Fraction(ac * ac * bc, h))
    m = (Fraction(ac, 2), Fraction(bc, 2))
    area = abs(t[0] * m[1] - t[1] * m[0]) / 2
    return area.numerator + area.denominator

