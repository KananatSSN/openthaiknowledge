"""ข้อ 16 — 56 of the 80 tickets: 7/10.

``check`` takes the small tickets away; n is the number of tickets for 100 baht."""
PARAMS = {'n': 24}
ANSWER = 0.7
TOL = 1e-09
VARIANTS = [{'n': 14}]


def solve(n=24):
    return 56 / (56 + n)


def check(n=24):
    box = [800] * 15 + [500] * 15 + [300] * 26 + [100] * n
    return sum(v >= 300 for v in box) / len(box)

