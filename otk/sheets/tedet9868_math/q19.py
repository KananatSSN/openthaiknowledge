"""ข้อ 19 — 5 · 5 · 7.

``check`` stacks layers; h is the height."""
PARAMS = {'h': 7}
ANSWER = 175
VARIANTS = [{'h': 8}]


def solve(h=7):
    return 5 * 5 * h


def check(h=7):
    return sum(25 for _ in range(h))

