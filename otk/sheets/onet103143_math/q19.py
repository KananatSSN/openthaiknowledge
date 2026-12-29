"""ข้อ 19 — The camera sees from 2 m (depression 45°) to 2√3 = 3.46 m (30°) along the road: 1.46 m.

√3 is taken as 1.73. ``check`` uses the tangent of the angle at the camera, to two decimals."""
import math

PARAMS = {'height': 2, 'root3': 1.73}
ANSWER = 1.46
TOL = 1e-6
VARIANTS = [{'height': 3}, {'height': 5}]


def solve(height=2, root3=1.73):
    return height * root3 - height


def check(height=2, root3=1.73):
    exact = height * (math.tan(math.radians(60)) - math.tan(math.radians(45)))
    return round(exact - height * (math.sqrt(3) - root3), 9)
