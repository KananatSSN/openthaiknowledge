"""ข้อ 22 — 18 teams of 3 with two ropes each.

``check`` forms the teams one by one; r is the number of ropes."""
PARAMS = {'r': 36}
ANSWER = 54
VARIANTS = [{'r': 30}]


def solve(r=36):
    return r // 2 * 3


def check(r=36):
    pupils = ropes = 0
    while ropes < r:
        pupils += 3
        ropes += 3 - 1
    return pupils

