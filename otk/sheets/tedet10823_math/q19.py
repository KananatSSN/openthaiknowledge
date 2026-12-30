"""ข้อ 19 — The ray goes down by 40° after the first mirror and up by 10° after the second: 90° + 10°.

``check`` reflects the direction vectors; b is the 25."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'b': 25}
ANSWER = 100
VARIANTS = [{'b': 28}]


def solve(b=25):
    return 90 + 2 * b - 40


def check(b=25):
    def flip(v, tilt):                       # mirror line tilted to the left of the vertical
        m = rect(1, radians(90 + tilt))
        return m * m * v.conjugate()
    v = flip(flip(1 + 0j, 20), b)
    return round(degrees(abs(phase(-v / 1j))), 6)

