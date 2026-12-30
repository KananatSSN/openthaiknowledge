"""ข้อ 12 — ∠ROS = 56° and ∠RQS = 28°, so 84°.

``check`` measures with coordinates; p is the 28."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'p': 28}
ANSWER = 84
TOL = 1e-09
VARIANTS = [{'p': 32}]


def solve(p=28):
    return 3 * p


def check(p=28):
    # P and S are opposite, so are Q and R
    s = 1 + 0j
    r = rect(1, radians(2 * p))
    u, v = -s, -r                                              # P and Q

    def angle(x, w, y):
        return degrees(abs(phase((x - w) / (y - w))))
    assert abs(angle(r, u, s) - p) < 1e-9
    return angle(r, 0, s) + angle(r, v, s)

