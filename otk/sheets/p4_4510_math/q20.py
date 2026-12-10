"""ข้อ 20 — the reflex angle of a 40° angle is 360° − 40° = 320° (option 4).

The answer is 360° − the angle. ``check`` measures the angle between the two rays with atan2 and goes the long way round."""

PARAMS = {'angle': 40}
ANSWER = 320
VARIANTS = [{'angle': 65}, {'angle': 150}, {'angle': 15}]
TOL = 1e-9


def solve(angle=40):
    return 360 - angle


def check(angle=40):
    import math
    a = math.degrees(math.atan2(math.sin(math.radians(angle)), math.cos(math.radians(angle))))
    return round(360 - (a % 360), 9)
