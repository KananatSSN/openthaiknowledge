"""ข้อ 14 — 36 cm by 12 cm.

``check`` adds the four sides; k is the number of rectangles."""
PARAMS = {'k': 3}
ANSWER = 96
VARIANTS = [{'k': 4}]


def solve(k=3):
    return 2 * (36 + 36 // k)


def check(k=3):
    lines = 36 * 4 + 2 * 36 * (k - 1)          # every line inside belongs to two rectangles
    return lines // k

