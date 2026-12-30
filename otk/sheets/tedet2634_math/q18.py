"""ข้อ 18 — 72 − 35 + 28.

``check`` takes the net loss; g is the 35."""
PARAMS = {'g': 35}
ANSWER = 65
VARIANTS = [{'g': 24}]


def solve(g=35):
    return 72 - g + 28


def check(g=35):
    return 72 - (g - 28)

