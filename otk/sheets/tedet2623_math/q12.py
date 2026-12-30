"""ข้อ 12 — 8 groups of 5 boys.

``check`` makes the groups one by one; g is the 32 girls."""
PARAMS = {'g': 32}
ANSWER = 40
VARIANTS = [{'g': 28}]


def solve(g=32):
    return g // 4 * 5


def check(g=32):
    boys = 0
    while g >= 4:
        g -= 4
        boys += 5
    return boys if g == 0 else None

