"""ข้อ 19 — (96 + 18)/2.

``check`` tries the numbers of apples; d is the 18."""
PARAMS = {'d': 18}
ANSWER = 57
VARIANTS = [{'d': 14}]


def solve(d=18):
    return (96 + d) // 2


def check(d=18):
    return next(a for a in range(97) if a - (96 - a) == d)

