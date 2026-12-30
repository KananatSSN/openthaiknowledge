"""ข้อ 21 — 100x + 70(15 − x) = 1320 gives x = 9.

``check`` tries the hours; s is the 1320."""
PARAMS = {'s': 1320}
ANSWER = 9
VARIANTS = [{'s': 1260}]


def solve(s=1320):
    return (s - 1050) // 30


def check(s=1320):
    return next(x for x in range(16) if 100 * x + 70 * (15 - x) == s)

