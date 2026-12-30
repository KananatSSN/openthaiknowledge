"""ข้อ 9 — 16 by 12.

``check`` takes the paths away; w is the width of the paths."""
PARAMS = {'w': 1}
ANSWER = 192
VARIANTS = [{'w': 2}]


def solve(w=1):
    return (17 - w) * (13 - w)


def check(w=1):
    return sum(not 5 <= x < 5 + w and not 6 <= y < 6 + w for x in range(17) for y in range(13))

