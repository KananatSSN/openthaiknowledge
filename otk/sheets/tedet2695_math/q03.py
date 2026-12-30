"""ข้อ 3 — 4 + 6 pieces.

``check`` takes the eaten pieces away; k is the number of quarters left on the second tray."""
PARAMS = {'k': 3}
ANSWER = 10
VARIANTS = [{'k': 2}]


def solve(k=3):
    return 8 // 2 + 8 * k // 4


def check(k=3):
    return 16 - 4 - (4 - k) * 2

