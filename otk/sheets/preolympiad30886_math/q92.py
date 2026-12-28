"""ข้อ 92 — ∠ADC = 180 − 140 = 40°, and OA = OD makes ∠OAD = 40°.

``check`` works with arcs: arc ADC is 280°, so arc AD is 100°."""

PARAMS = {'abc': 140}
ANSWER = 40
VARIANTS = [{'abc': 130}, {'abc': 115}, {'abc': 155}]


def solve(abc=140):
    return 180 - abc


def check(abc=140):
    arc_ad = 2 * abc - 180                       # the arc A–D–C less the half circle D–C
    return (180 - arc_ad) / 2
