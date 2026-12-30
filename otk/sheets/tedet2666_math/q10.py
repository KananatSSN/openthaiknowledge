"""ข้อ 10 — 75 cubes, the corners white: 37 black ones.

``check`` goes through all cubes; d is the depth."""
PARAMS = {'d': 3}
ANSWER = 37
VARIANTS = [{'d': 5}]


def solve(d=3):
    return 5 * 5 * d // 2


def check(d=3):
    return sum((x + y + z) % 2 for x in range(5) for y in range(5) for z in range(d))

