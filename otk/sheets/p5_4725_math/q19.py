"""ข้อ 19 — with AB ∥ CD and the transversal rising to the right, the upper-left angle a = 140° and the lower-left angle h at the other line are supplementary: h = 40° (option 4).

The answer is h. ``check`` builds the transversal's direction from a, then measures the angle between the leftward ray of CD and the transversal's downward ray with atan2."""

PARAMS = {'a': 140}
ANSWER = 40
VARIANTS = [{'a': 120}, {'a': 105}, {'a': 155}]
TOL = 1e-9


def solve(a=140):
    return 180 - a


def check(a=140):
    import math
    t = math.radians(180 - a)
    down = (-math.cos(t), -math.sin(t))
    left = (-1.0, 0.0)
    ang = math.degrees(math.atan2(left[0] * down[1] - left[1] * down[0], left[0] * down[0] + left[1] * down[1]))
    return round(abs(ang), 9)
