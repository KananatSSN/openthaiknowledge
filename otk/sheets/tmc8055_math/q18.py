"""ข้อ 18 — DE // AB makes ADE isosceles, DE = AE = 2, and DE/AB = CE/CA = 5/7, so AB = 14/5 (no option; ค has 14/7).

``check`` builds the triangle with coordinates; ae and ec are the two parts."""
from fractions import Fraction

PARAMS = {'ae': 2, 'ec': 5}
ANSWER = Fraction(14, 5)
VARIANTS = [{'ae': 3, 'ec': 4}]


def solve(ae=2, ec=5):
    return Fraction(ae * (ae + ec), ec)


def check(ae=2, ec=5):
    # A(0, 0), AD along the x-axis, C = ac(3/5, −4/5), B = t(3/5, 4/5); E on AC, D = E + s(3/5, 4/5) on the x-axis
    ac = Fraction(ae + ec)
    ex, ey = Fraction(3, 5) * ae, Fraction(-4, 5) * ae
    s = -ey / Fraction(4, 5)
    dx = ex + s * Fraction(3, 5)
    # line C–D meets the ray AB: C + u(D − C) = t(3/5, 4/5)
    cx, cy = ac * Fraction(3, 5), ac * Fraction(-4, 5)
    vx, vy = dx - cx, -cy
    # 4x = 3y on the ray
    u = (3 * cy - 4 * cx) / (4 * vx - 3 * vy)
    return (cx + u * vx) / Fraction(3, 5)

