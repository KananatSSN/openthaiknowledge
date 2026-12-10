"""ข้อ 25 — hospital at (0, 0), home (600, 0), temple (0, 800), school (−1500, 800): home − school = (2100, −800), east and south, so the
home is south-east of the school (option 4).

The answer is the compass direction. ``solve`` reads the signs; ``check`` uses the bearing angle.
"""

import math

PARAMS = {"home": 600, "temple": 800, "school": 1500}
ANSWER = "SE"
VARIANTS = [{"temple": -800}, {"home": -2000}, {"home": -2000, "temple": -800}]


def solve(home=600, temple=800, school=1500):
    dx, dy = home + school, -temple
    return ("N" if dy > 0 else "S") + ("E" if dx > 0 else "W")


def check(home=600, temple=800, school=1500):
    ang = math.degrees(math.atan2(-temple, home + school)) % 360
    return {0: "NE", 1: "NW", 2: "SW", 3: "SE"}[int(ang // 90)]
