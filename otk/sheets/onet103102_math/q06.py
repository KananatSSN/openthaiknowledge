"""ข้อ 6 — The box 6 · 8 = 48 loses 5 + 6 + 5 + 6 = 22: 26.

``check`` uses the coordinates; dy is the height of D."""
PARAMS = {'dy': 6}
ANSWER = 26
VARIANTS = [{'dy': 5}]


def solve(dy=6):
    return 48 - 5 - 6 - 2 * (dy - 1) / 2 - 4 * (9 - dy) / 2


def check(dy=6):
    p = [(4, 9), (2, 4), (6, 1), (8, dy)]
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2

