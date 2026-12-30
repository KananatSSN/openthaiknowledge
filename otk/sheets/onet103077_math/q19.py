"""ข้อ 19 — 10000/40 = 250.

``check`` tries the areas; h is the 40."""
PARAMS = {'h': 40}
ANSWER = 250
VARIANTS = [{'h': 25}]


def solve(h=40):
    return 10000 // h


def check(h=40):
    return next(a for a in range(1, 10001) if a * h == 10 * 1000)

