"""ข้อ 9 — Back 21 · 15 − 9 · 7 = 252, bottom 210, left side 150 and the hidden wall of the groove 70: 682.

``check`` counts the unit faces of the cubes that look to the back, down or left; t is the depth of the groove."""
PARAMS = {'t': 7}
ANSWER = 682
VARIANTS = [{'t': 6}]


def solve(t=7):
    return 21 * 15 - 9 * t + 21 * 10 + 15 * 10 + t * 10


def check(t=7):
    body = {(x, y, z) for x in range(21) for y in range(10) for z in range(15) if not (6 <= x < 15 and z >= 15 - t)}
    return sum(((x, y + 1, z) not in body) + ((x, y, z - 1) not in body) + ((x - 1, y, z) not in body) for x, y, z in body)

