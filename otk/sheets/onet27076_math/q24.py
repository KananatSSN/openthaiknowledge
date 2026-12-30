"""ข้อ 24 — ∠OED = 30°, so ∠CED = 65°; ∠COE = 110° gives ∠CDE = 55° and ∠BDE = 125°.

``check`` measures with coordinates; c is the 35."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'c': 35}
ANSWER = 125
TOL = 1e-09
VARIANTS = [{'c': 40}]


def solve(c=35):
    return 180 - (180 - 2 * c) / 2


def check(c=35):
    e = 1 + 0j
    d = rect(1, radians(-120))
    c1 = rect(1, radians(180 - 2 * c))
    b = d + (d - c1)
    return degrees(abs(phase((b - d) / (e - d))))

