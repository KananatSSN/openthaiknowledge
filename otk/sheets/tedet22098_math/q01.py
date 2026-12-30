"""ข้อ 1 — 960 ÷ 4.

``check`` tries the weight; s is the weight of the limestone."""
PARAMS = {'s': 960}
ANSWER = 240
VARIANTS = [{'s': 800}]


def solve(s=960):
    return s // 4


def check(s=960):
    return next(r for r in range(1, s) if r + r + r + r == s)

