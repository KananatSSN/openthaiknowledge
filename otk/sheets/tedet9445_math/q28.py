"""ข้อ 28 — x + y = 3 and x² + y² = 5, so xy = 2.

``check`` searches the edges; h is the height 3 and w three times the variance."""
from statistics import mean, pvariance

PARAMS = {'h': 3, 'w': 2}
ANSWER = 22
VARIANTS = [{'h': 4, 'w': 6}]


def solve(h=3, w=2):
    s = 6 - h
    sq = w + 12 - h * h                          # the squares of the three edges add to w + 12
    return 2 * ((s * s - sq) // 2 + h * s)


def check(h=3, w=2):
    for i in range(1, 40):
        for j in range(1, 40):
            d = [i / 4, j / 4, h] * 4
            if mean(d) == 2 and abs(pvariance(d) - w / 3) < 1e-9:
                x, y = d[:2]
                return 2 * (x * y + x * h + y * h)
    return None

