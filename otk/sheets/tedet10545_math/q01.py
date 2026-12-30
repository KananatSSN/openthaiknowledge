"""ข้อ 1 — The small radius covers 14 − 12 and the 3 of the overlap.

``check`` walks along the line of centres in tenths; w is the overlap."""
PARAMS = {'w': 3}
ANSWER = 5
VARIANTS = [{'w': 4}]


def solve(w=3):
    return 14 - 12 + w


def check(w=3):
    return next(r for r in range(1, 14) if sum(10 * (14 - r) <= x < 120 for x in range(140)) == 10 * w)

