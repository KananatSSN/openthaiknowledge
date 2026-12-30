"""ข้อ 7 — 125, 132 and 124.

``check`` works in metres and centimetres apart; d is the 8 cm."""
PARAMS = {'d': 8}
ANSWER = 124
VARIANTS = [{'d': 11}]


def solve(d=8):
    return min(125, 125 + 7, 125 + 7 - d)


def check(d=8):
    kate = 1 * 100 + 25
    heights = sorted([kate, kate + 7, kate + 7 - d])
    return heights[0]

