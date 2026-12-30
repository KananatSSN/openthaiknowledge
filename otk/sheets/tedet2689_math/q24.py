"""ข้อ 24 — ABC is equilateral, CAD = 90°, so CDA = 45° and ADB = 15°; in general from triangle BCD with BD = 2 sin(a/2) and BC = 1.

``check`` computes with coordinates; a is the angle DAB and e the angle ABC."""
import math

PARAMS = {'a': 150, 'e': 60}
ANSWER = 30
TOL = 1e-06
VARIANTS = [{'a': 90, 'e': 90}]


def solve(a=150, e=60):
    bd = 2 * math.sin(math.radians(a / 2))
    dbc = math.radians(e - (180 - a) / 2)
    return math.degrees(math.atan2(math.sin(dbc), bd - math.cos(dbc)))


def check(a=150, e=60):
    # B at the origin, A one unit to the right, C and D by turning
    pc = (math.cos(math.radians(e)), math.sin(math.radians(e)))
    pd = (1 - math.cos(math.radians(a)), math.sin(math.radians(a)))
    v, w = (-pd[0], -pd[1]), (pc[0] - pd[0], pc[1] - pd[1])
    return math.degrees(math.acos((v[0] * w[0] + v[1] * w[1]) / math.hypot(*v) / math.hypot(*w)))

