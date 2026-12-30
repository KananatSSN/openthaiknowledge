"""ข้อ 15 — 27 + 32.

``check`` shares the total with the difference; d is the 5."""
PARAMS = {'d': 5}
ANSWER = 59
VARIANTS = [{'d': 8}]


def solve(d=5):
    return 27 + (27 + d)


def check(d=5):
    return next(t for t in range(200) if (t - d) == 2 * 27)

