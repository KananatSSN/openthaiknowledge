"""ข้อ 4 — 30 · 40 · 15 = 18000.

``check`` fills layers of 1 cm; h is the height."""
PARAMS = {'h': 20}
ANSWER = 18000
VARIANTS = [{'h': 24}]


def solve(h=20):
    return 30 * 40 * h * 3 // 4


def check(h=20):
    v, level = 0, 0
    while 4 * level < 3 * h:
        v, level = v + 30 * 40, level + 1
    return v

