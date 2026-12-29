"""ข้อ 28 — Centre (1, −5); the radius to (2, 3) has slope 8, so L has slope −1/8 and passes (4, −43/8).

``check`` asks for a right angle between the radius and the way to each point."""
from fractions import Fraction as F

PARAMS = {'px': 2, 'py': 3}
ANSWER = '1'
VARIANTS = [{'px': 0, 'py': 3}]
_O = ((F(4), F(-43, 8)), (F(5), F(-9, 2)), (F(2), F(-13)), (F(3), F(-11)))


def solve(px=2, py=3):
    m = -F(px - 1, py + 5)
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1) if y + 5 == m * (x - 1)) or 'ไม่มี'


def check(px=2, py=3):
    if px * px - 2 * px + py * py + 10 * py != 39:
        return None
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1) if (x - 1) * (px - 1) + (y + 5) * (py + 5) == 0) or 'ไม่มี'
