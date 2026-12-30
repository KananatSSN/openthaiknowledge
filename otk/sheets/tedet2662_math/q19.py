"""ข้อ 19 — 115 like bananas or oranges.

``check`` tries the numbers; d is the 23."""
PARAMS = {'d': 23}
ANSWER = 46
VARIANTS = [{'d': 15}]


def solve(d=23):
    return (322 - 124 - 83 - d) // 2


def check(d=23):
    return next(v for v in range(322) if 124 + (v + d) + v + 83 == 322)

