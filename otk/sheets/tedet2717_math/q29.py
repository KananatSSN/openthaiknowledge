"""ข้อ 29 — AC = AE and AE is parallel to BC, so all angles there are 60°: BC = 20 and FC = 5.

``check`` places the points; a is the length AE."""
import math

PARAMS = {'a': 10}
ANSWER = 15
VARIANTS = [{'a': 12}]


def solve(a=10):
    return 2 * a - a // 2


def check(a=10):
    for deg in range(1, 90):                  # the angle at E and at ACB
        d = -a * math.tan(math.radians(deg))      # A = (0, 0), E = (a, 0), D = (0, d)
        fc, depth = a * math.cos(math.radians(deg)), -a * math.sin(math.radians(deg))
        if abs(depth - d * (1 - fc / a)) < 1e-9:      # C lies on DE
            return round(-depth * math.tan(math.radians(deg)))

