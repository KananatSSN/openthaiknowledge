"""ข้อ 18 — the reflex angle of a 50° angle is 360° − 50° = 310° (option 1).

The answer is 360° − the angle. ``check`` measures the angle between the two rays with atan2 and goes the long way round."""

PARAMS = {'angle': 50}
ANSWER = 310
VARIANTS = [{'angle': 35}, {'angle': 120}, {'angle': 75}]
TOL = 1e-9


def solve(angle=50):
    return 360 - angle


def check(angle=50):
    import math
    a = math.degrees(math.atan2(math.sin(math.radians(angle)), math.cos(math.radians(angle))))
    return round(360 - (a % 360), 9)
