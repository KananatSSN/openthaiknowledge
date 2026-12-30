"""ข้อ 6 — Eight such triangles.

``check`` uses coordinates; s is the shaded area."""
PARAMS = {'s': 15}
ANSWER = 120
VARIANTS = [{'s': 12}]


def solve(s=15):
    return 8 * s


def check(s=15):
    # rectangle 2w × 2h: the shaded triangle is wh/2
    wh = 2 * s
    return 2 * 2 * wh

