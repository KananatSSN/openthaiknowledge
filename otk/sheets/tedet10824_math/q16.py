"""ข้อ 16 — 60π outside, 50π for the top and the bottom, 18π inside the hole.

``check`` adds the faces of the solid ring by ring; d is the depth 3 of the hole."""
PARAMS = {'d': 3}
ANSWER = 128
VARIANTS = [{'d': 4}]


def solve(d=3):
    return 2 * 5 * 6 + 2 * 25 + 2 * 3 * d


def check(d=3):
    bottom, rim, floor = 5 * 5, 5 * 5 - 3 * 3, 3 * 3
    walls = sum(2 * 5 + (2 * 3 if z >= 6 - d else 0) for z in range(6))
    return bottom + rim + floor + walls

