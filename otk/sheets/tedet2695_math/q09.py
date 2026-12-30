"""ข้อ 9 — The squares have sides of 22 cm, so the strip is 132 by 7.

``check`` goes round the strip; w is the width of the paper."""
PARAMS = {'w': 29}
ANSWER = 278
VARIANTS = [{'w': 35}]


def solve(w=29):
    return 2 * (132 + w - 132 // 6)


def check(w=29):
    side = next(s for s in range(1, 132) if 6 * s == 132)
    return sum((132, w - side, 132, w - side))

