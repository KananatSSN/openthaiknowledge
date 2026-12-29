"""ข้อ 47 — Σx² = 60(100 + 22²) = 35,040; the other 50 have mean 20 and 24,800/50 − 400.

``check`` splits the variance into the parts within and between the groups."""
PARAMS = {'each': 32}                           # the mark of the ten
ANSWER = 96
VARIANTS = [{'each': 27}, {'each': 17}]


def solve(each=32):
    left = 60 * (100 + 22 ** 2) - 10 * each ** 2
    return left / 50 - ((1320 - 10 * each) / 50) ** 2


def check(each=32):
    m = (1320 - 10 * each) / 50
    return (60 * 100 - 10 * (each - 22) ** 2 - 50 * (m - 22) ** 2) / 50
