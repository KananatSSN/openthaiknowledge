"""ข้อ 17 — Base 8 and height 8.

``check`` takes the folded corners off the 16 by 8 rectangle; s is the side of the paper."""
PARAMS = {'s': 16}
ANSWER = 64
VARIANTS = [{'s': 12}]


def solve(s=16):
    return s // 2 * (s // 2)


def check(s=16):
    # two right isosceles triangles with legs s/2 are folded in
    return s * (s // 2) - 2 * ((s // 2) ** 2 // 2)

