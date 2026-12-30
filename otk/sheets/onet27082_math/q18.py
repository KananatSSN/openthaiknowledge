"""ข้อ 18 — 2s = g + 8 and 2g = 3s + 2 give s = 18, g = 28: 46.

``check`` tries the numbers; d is the 8."""
PARAMS = {'d': 8}
ANSWER = 46
VARIANTS = [{'d': 6}]


def solve(d=8):
    s = 2 * d + 2
    return s + 2 * s - d


def check(d=8):
    return next(s + g for s in range(1, 100) for g in range(s, 200) if 2 * s - g == d and 2 * g - 3 * s == 2)

