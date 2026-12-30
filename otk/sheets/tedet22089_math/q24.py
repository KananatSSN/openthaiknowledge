"""ข้อ 24 — The two angles with the mirror add up to 120°.

``check`` uses the triangle on the lower mirror; s is the angle of the solid ray."""
PARAMS = {'s': 46}
ANSWER = 74
VARIANTS = [{'s': 50}]


def solve(s=46):
    return 120 - s


def check(s=46):
    # triangle of the lower mirror and both rays: s, A and 180° − 120° at the crossing point
    return next(a for a in range(1, 180) if s + a + (180 - 120) == 180)

