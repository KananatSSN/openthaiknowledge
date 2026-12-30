"""ข้อ 14 — 23,584.

``check`` compares from the largest digit down; f is the first factor."""
PARAMS = {'f': 352}
ANSWER = 4
VARIANTS = [{'f': 382}]


def solve(f=352):
    return next(d for d in range(10) if f * 67 < 20280 + 1000 * d)


def check(f=352):
    best = None
    for d in range(9, -1, -1):
        if int(f'2{d}280') > f * 67:
            best = d
    return best

