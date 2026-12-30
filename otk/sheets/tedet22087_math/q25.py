"""ข้อ 25 — 62 = y + 40 · 10/50, so y = 54.

``check`` tries the mean; d is the difference of the means."""
PARAMS = {'d': 40}
ANSWER = 94
VARIANTS = [{'d': 30}]


def solve(d=40):
    return 62 - d * 10 // 50 + d


def check(d=40):
    return next(x for x in range(101) if 10 * x + 40 * (x - d) == 50 * 62)

