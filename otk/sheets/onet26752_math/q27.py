"""ข้อ 27 — AC > 30 − 18 = 12, so 13.

``check`` tries the lengths; bc is the 18."""
PARAMS = {'bc': 18}
ANSWER = 13
VARIANTS = [{'bc': 15}]


def solve(bc=18):
    return 30 - bc + 1


def check(bc=18):
    return next(k for k in range(1, 100) if k + bc > 30 and k + 30 > bc and bc + 30 > k)

