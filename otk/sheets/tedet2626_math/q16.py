"""ข้อ 16 — 5, 10 and 9.

``check`` tries the sweets of Ron; t is the 24."""
PARAMS = {'t': 24}
ANSWER = 9
VARIANTS = [{'t': 34}]


def solve(t=24):
    ron = (t + 1) // 5
    return 2 * ron - 1


def check(t=24):
    return next(2 * r - 1 for r in range(1, 50) if r + 2 * r + 2 * r - 1 == t)

