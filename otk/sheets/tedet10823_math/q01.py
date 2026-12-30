"""ข้อ 1 — 36 + 12s = 132.

``check`` adds the areas for each slant height; t is the 132."""
PARAMS = {'t': 132}
ANSWER = 8
VARIANTS = [{'t': 96}]


def solve(t=132):
    return (t - 36) / 12


def check(t=132):
    return next(s / 10 for s in range(1, 1000) if 36 + 4 * 6 * s / 10 / 2 == t)

