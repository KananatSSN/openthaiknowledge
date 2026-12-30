"""ข้อ 23 — 3/16 of the square.

``check`` goes round the corners; s is the area of the square."""
PARAMS = {'s': 576}
ANSWER = 108
VARIANTS = [{'s': 400}]


def solve(s=576):
    return s * 3 // 16


def check(s=576):
    # coordinates in quarters of the side
    p = [(0, 2), (1, 3), (2, 2), (2, 0)]
    area = abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(4))) / 2
    return area * s / 16

