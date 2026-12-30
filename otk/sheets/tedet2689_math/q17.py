"""ข้อ 17 — 90 + 25 + 35.

``check`` computes with coordinates; b is the angle B."""
import math

PARAMS = {'b': 25}
ANSWER = 150
TOL = 1e-06
VARIANTS = [{'b': 32}]


def solve(b=25):
    return 90 + b + 35


def check(b=25):
    # A at the origin, B and D on the axes at distance 1; C is where the lines from B and D meet
    tb, td = math.tan(math.radians(b)), math.tan(math.radians(35))
    x = td * (1 - tb) / (1 - tb * td)
    y = tb * (1 - x)
    v, w = (1 - x, -y), (-x, 1 - y)
    return math.degrees(math.acos((v[0] * w[0] + v[1] * w[1]) / math.hypot(*v) / math.hypot(*w)))

