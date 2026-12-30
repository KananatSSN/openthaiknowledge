"""ข้อ 28 — 60 turns in 23 jumps: 14 · 3 + 9 · 2.

``check`` tries the numbers; t is the number of turns."""
PARAMS = {'t': 64}
ANSWER = 14
VARIANTS = [{'t': 62}]


def solve(t=64):
    x = t - 4 - 2 * 23
    return x if x > 23 - x else None


def check(t=64):
    return next(x for x in range(24) if x > 23 - x and 4 + 3 * x + 2 * (23 - x) == t)

