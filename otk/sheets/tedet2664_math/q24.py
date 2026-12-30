"""ข้อ 24 — 342 people, 180 men and 162 women.

``check`` tries the women; d is the 18."""
PARAMS = {'d': 18}
ANSWER = 180
VARIANTS = [{'d': 24}]


def solve(d=18):
    return (116 + 373 - 147 + d) // 2


def check(d=18):
    return next(w + d for w in range(500) if w + (w + d) + 147 - 373 == 116)

