"""ข้อ 37 — 2w + 5h = 80, so the area is greatest at 2w = 5h = 40: 20 · 8 = 160.

``check`` tries heights."""
PARAMS = {'cells': 4}
ANSWER = 160
VARIANTS = [{'cells': 3}]


def solve(cells=4):
    return 80 * 80 / (8 * (cells + 1))


def check(cells=4):
    return max(h * (80 - (cells + 1) * h) / 2 for h in (k / 40 for k in range(3200 // (cells + 1) + 1)))
