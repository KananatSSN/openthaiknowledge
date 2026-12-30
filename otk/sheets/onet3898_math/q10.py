"""ข้อ 10 — ∠C = 100° and ∠B = ∠D = 80°. The answer is the option number.

``check`` measures with coordinates; a is the 100."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'a': 100}
ANSWER = 3
VARIANTS = [{'a': 80}]


def solve(a=100):
    return 3 if a == 100 else None


def check(a=100):
    p = [0j, 3 + 0j, 3 + rect(3, radians(a)), rect(3, radians(a))]            # A, B, C, D

    def angle(i):
        return round(degrees(abs(phase((p[i - 1] - p[i]) / (p[(i + 1) % 4] - p[i])))), 6)
    ok = (angle(1) == 100, angle(2) == 80, angle(3) == 80, abs(abs(p[2] - p[1]) - 3.1) < 1e-9)
    good = [k for k, w in enumerate(ok, 1) if w]
    return good[0] if good == [3] else None

