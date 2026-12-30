"""ข้อ 5 — 108 − 30.

``check`` goes round the corners; n is the height of the notch."""
PARAMS = {'n': 4}
ANSWER = 78
VARIANTS = [{'n': 2}]


def solve(n=4):
    return (12 + 15) * 8 // 2 - 15 * n // 2


def check(n=4):
    p = [(0, 0), (11, n), (15, 0), (13, 8), (1, 8)]
    return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(5))) // 2

