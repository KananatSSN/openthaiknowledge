"""ข้อ 6 — 236 ÷ 4.

``check`` tries the numbers; g is the 48."""
PARAMS = {'g': 48}
ANSWER = 59
VARIANTS = [{'g': 52}]


def solve(g=48):
    return (320 - 3 * g + 60) // 4


def check(g=48):
    return next(v for v in range(200) if v + v + v + v + g + g + g == 320 + 60)

