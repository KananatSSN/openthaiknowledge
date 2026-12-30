"""ข้อ 25 — BCD is equilateral, so DAB = 49° and DAC = 19°; in general from triangle ABC with AC = 2 sin(d/2) and BC = 1.

``check`` computes with coordinates; d is the angle ADC and e the angle DCB."""
import math

PARAMS = {'d': 142, 'e': 60}
ANSWER = 30
TOL = 1e-06
VARIANTS = [{'d': 90, 'e': 90}]


def solve(d=142, e=60):
    ac = 2 * math.sin(math.radians(d / 2))
    acb = math.radians(e - (180 - d) / 2)
    return math.degrees(math.atan2(math.sin(acb), ac - math.cos(acb)))


def check(d=142, e=60):
    # C at the origin, D one unit to the right, B and A by turning
    pb = (math.cos(math.radians(e)), math.sin(math.radians(e)))
    pa = (1 - math.cos(math.radians(d)), math.sin(math.radians(d)))
    v, w = (-pa[0], -pa[1]), (pb[0] - pa[0], pb[1] - pa[1])
    return math.degrees(math.acos((v[0] * w[0] + v[1] * w[1]) / math.hypot(*v) / math.hypot(*w)))

