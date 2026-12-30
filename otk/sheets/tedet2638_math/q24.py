"""ข้อ 24 — One weight is 30 g, the mango 210 g.

``check`` adds small weights until the scale is level; m is the 7 weights of the mango."""
PARAMS = {'m': 7}
ANSWER = 30
VARIANTS = [{'m': 8}]


def solve(m=7):
    weight = 3 * 90 // 9
    return (m * weight + 90) // 10


def check(m=7):
    weight = next(v for v in range(1, 500) if 9 * v == 3 * 90)
    left = sum([weight] * m) + 90
    right = small = 0
    while right < left:
        right += 10
        small += 1
    return small if right == left else None

