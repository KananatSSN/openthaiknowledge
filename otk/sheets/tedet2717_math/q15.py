"""ข้อ 15 — The angles at C add up to the other two angles of the triangle, so 180 − 90 is left.

``check`` measures the angle from the points; b is the angle at B and D."""
import math

PARAMS = {'b': 90}
ANSWER = 90
VARIANTS = [{'b': 70}]


def solve(b=90):
    a = 32
    acb = 180 - b - a
    return 180 - acb - a


def check(b=90):
    t = math.radians(b)
    pa = 8 * complex(math.cos(t), math.sin(t))
    pc, pd = 5, 5 + 8
    pe = pd + 5 * complex(-math.cos(t), math.sin(t))
    z = (pa - pc) / (pe - pc)
    return round(math.degrees(math.atan2(z.imag, z.real)))

