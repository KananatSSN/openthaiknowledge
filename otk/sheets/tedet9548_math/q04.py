"""ข้อ 4 — 135° and 45° + 90° + 90°.

``check`` takes the free angles from full and straight angles; s is the angle of the square."""
PARAMS = {'s': 90}
ANSWER = 360
VARIANTS = [{'s': 60}]


def solve(s=90):
    return (180 - 45) + (45 + s + 90)


def check(s=90):
    # around the corner of b only the angle under the fox is left
    free = 360 - 45 - s - 90
    a = next(x for x in range(1, 180) if 2 * x + 2 * 45 == 360)
    return a + 360 - free

