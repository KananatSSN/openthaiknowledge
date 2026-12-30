"""ข้อ 3 — 4 + 8.

``check`` walks around the figure and takes the height of F over DE; h is AB."""
PARAMS = {'h': 4}
ANSWER = 12
VARIANTS = [{'h': 3}]


def solve(h=4):
    return h + 8


def check(h=4):
    # D, C, B, A, F: up 8, right, up h, right 12
    x = y = 0
    for dx, dy in ((0, 8), (6, 0), (0, h), (12, 0)):
        x, y = x + dx, y + dy
    return y

