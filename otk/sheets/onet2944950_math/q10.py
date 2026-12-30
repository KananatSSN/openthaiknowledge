"""ข้อ 10 — Roof 22/7 · 7 · 9 = 198 and side 2 · 22/7 · 7 · 4 = 176; without the opening 374 − 14 = 360.

``check`` adds the strips; h is the 4."""
PARAMS = {'h': 4}
ANSWER = 360
TOL = 1e-06
VARIANTS = [{'h': 3}]


def solve(h=4):
    return 198 + 44 * h - 14


def check(h=4):
    rim = 2 * 22 / 7 * 7
    return sum(rim / 1000 * 9 / 2 + rim / 1000 * h for _ in range(1000)) - 14

