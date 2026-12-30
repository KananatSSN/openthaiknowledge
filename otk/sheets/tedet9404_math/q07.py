"""ข้อ 7 — 25 · 10 · 3.

``check`` compares two volumes of water; r is the rise."""
PARAMS = {'r': 3}
ANSWER = 750
VARIANTS = [{'r': 2}]


def solve(r=3):
    return 25 * 10 * r


def check(r=3):
    low = 9
    return 25 * 10 * (low + r) - 25 * 10 * low

