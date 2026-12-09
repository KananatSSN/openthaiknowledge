"""ข้อ 19 — cylinder (R₁, H₁) and cone (R₂, H₂): (ก) equal volumes and heights give R₂ = √3·R₁, true; (ข) equal volumes and radii give H₂ = 3H₁,
true; (ค) R₁ = 2R₂, H₁ = 2H₂ makes the cylinder 24 times the cone, not 4, false; (ง) R₂ = 2R₁, H₂ = 2H₁ makes it 3/8, not 3/4, false: 2 true.

The answer is the number of true statements. ``solve`` uses volume ratios exactly; ``check`` tests each claim numerically at sample sizes.
"""

import math
from fractions import Fraction

PARAMS = {"claims": (Fraction(4), Fraction(3, 4))}
ANSWER = 2
VARIANTS = [{"claims": (Fraction(24), Fraction(3, 8))}, {"claims": (Fraction(24), Fraction(3, 4))}, {"claims": (Fraction(12), Fraction(3, 8))}]


def solve(claims=(Fraction(4), Fraction(3, 4))):
    ratio_c = Fraction(3) * 2 ** 2 * 2          # cylinder/cone = 3(R₁/R₂)²(H₁/H₂)
    ratio_d = Fraction(3) * Fraction(1, 2) ** 2 * Fraction(1, 2)
    return 2 + (ratio_c == claims[0]) + (ratio_d == claims[1])


def check(claims=(Fraction(4), Fraction(3, 4))):
    def cyl(r, h):
        return math.pi * r * r * h

    def cone(r, h):
        return math.pi * r * r * h / 3

    r1, h = 1.7, 2.3
    a = math.isclose(cyl(r1, h), cone(math.sqrt(3) * r1, h))
    b = math.isclose(cyl(r1, h), cone(r1, 3 * h))
    c = math.isclose(cyl(2 * r1, 2 * h), float(claims[0]) * cone(r1, h))
    d = math.isclose(cyl(r1, h), float(claims[1]) * cone(2 * r1, 2 * h))
    return a + b + c + d
