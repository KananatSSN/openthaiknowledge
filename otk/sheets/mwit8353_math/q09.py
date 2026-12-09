"""ข้อ 9 — two parallels cut by two lines meeting at a right angle between them; the second line makes 121° with the lower parallel, so the
first makes 121° − 90° = 31° with the upper one (option 1).

The answer is the shaded angle. ``check`` sets the lines' directions and measures the angle between rays.
"""

import math

PARAMS = {"given": 121.0}
ANSWER = 31.0
VARIANTS = [{"given": 130.0}, {"given": 100.0}, {"given": 145.0}]
TOL = 1e-9


def solve(given=121.0):
    return given - 90


def check(given=121.0):
    d2 = math.radians(180 + given)                # lower-right ray of the second line, measured from the left ray of the lower parallel
    d1 = d2 + math.pi / 2                         # the first line is perpendicular
    ux, uy = math.cos(d1), math.sin(d1)
    if uy < 0:
        ux, uy = -ux, -uy                         # the upward ray
    return math.degrees(math.atan2(uy, ux))       # against the upper parallel's right ray
