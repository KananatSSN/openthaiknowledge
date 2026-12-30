"""ข้อ 14 — BC = 120/3 = 40 and BD : DC = 120 : 80 (with these lengths the triangle is flat; the ratios still hold).

``check`` searches the lengths with the right ratios; e is the 20."""
from fractions import Fraction

PARAMS = {'e': 20}
ANSWER = 24
VARIANTS = [{'e': 30}]


def solve(e=20):
    bc = Fraction(120 * e, 60)
    return bc * 120 / (120 + 60 + e)


def check(e=20):
    # areas: ABE : CBE = 60 : e and the point E is as far from AB as from BC, so 120 : BC = 60 : e
    bc = next(Fraction(i, 4) for i in range(1, 2000) if Fraction(i, 4) * 60 == 120 * e)
    return next(Fraction(i, 7) for i in range(1, 7 * 200) if Fraction(i, 7) * (60 + e) == 120 * (bc - Fraction(i, 7)))

