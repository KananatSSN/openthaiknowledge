"""ข้อ 8 — The small diameter is the large radius: 4 · 6.

``check`` goes along the diameter; r is the small radius."""
PARAMS = {'r': 6}
ANSWER = 24
VARIANTS = [{'r': 7}]


def solve(r=6):
    return 2 * (2 * r)


def check(r=6):
    edge = 0
    centre = edge + r + r
    return 2 * (centre - edge)

