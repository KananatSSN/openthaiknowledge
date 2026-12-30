"""ข้อ 18 — 210 − 114 = 96, so the two weigh 48 on average.

``check`` tries the mean; m is the 42."""
PARAMS = {'m': 42}
ANSWER = 48
VARIANTS = [{'m': 40}]


def solve(m=42):
    return (5 * m - 114) / 2


def check(m=42):
    return next(k / 2 for k in range(400) if 30 + 50 + 34 + k == 5 * m)

