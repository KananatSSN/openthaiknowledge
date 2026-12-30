"""ข้อ 22 — 100 + 100 − 8 · wrong = 160 gives 5 wrong.

``check`` tries the numbers; s is the score."""
PARAMS = {'s': 160}
ANSWER = 15
VARIANTS = [{'s': 136}]


def solve(s=160):
    return 20 - (200 - s) // 8


def check(s=160):
    return next(r for r in range(21) if 100 + 5 * r - 3 * (20 - r) == s)

