"""ข้อ 15 — 8 · 13 · 6.

``check`` takes the water from the box; h is the height of the water."""
PARAMS = {'h': 9}
ANSWER = 624
VARIANTS = [{'h': 10}]


def solve(h=9):
    return 8 * 13 * (15 - h)


def check(h=9):
    return 8 * 13 * 15 - sum(8 * 13 for _ in range(h))

