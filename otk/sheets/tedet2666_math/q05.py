"""ข้อ 5 — 25, 21, 17, 13, 9, 5, 1.

``check`` goes up layer by layer; a is the number of boxes at the bottom."""
PARAMS = {'a': 25}
ANSWER = 7
VARIANTS = [{'a': 33}]


def solve(a=25):
    return (a - 1) // 4 + 1


def check(a=25):
    layer = 1
    while a > 1:
        a -= 4
        layer += 1
    return layer if a == 1 else None

