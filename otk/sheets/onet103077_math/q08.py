"""ข้อ 8 — 10 · 4 · 4 = 160.

``check`` takes the water away from the whole; h is the height of the oil."""
PARAMS = {'h': 4}
ANSWER = 160
VARIANTS = [{'h': 5}]


def solve(h=4):
    return 40 * h


def check(h=4):
    return 10 * 4 * (3 + h) - 10 * 4 * 3

