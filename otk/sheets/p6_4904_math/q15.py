"""ข้อ 15 — 4% a year on 9000 is 360, so 9000 + 360 = 9360 baht after a year (option 4).

The answer is the balance. The item asks for the way to compute it; the answer records its value. ``check`` multiplies by 1.04."""

from fractions import Fraction

PARAMS = {'P': 9000, 'r': 4}
ANSWER = 9360
VARIANTS = [{'r': 3}, {'P': 12000}, {'P': 2500, 'r': 6}]
TOL = 1e-9
NOTE = "The paper prints 'ร้อยละ 4 บาทต่อปี'; it is read as 4% a year, as the key does."


def solve(P=9000, r=4):
    v = P + Fraction(P * r, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(P=9000, r=4):
    return P * (1 + r / 100)
