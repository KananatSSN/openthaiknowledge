"""ข้อ 7 — Together 65, and (65 − 17)/2 = 24.

``check`` tries the weights; m is the 32.5."""
PARAMS = {'m': 32.5}
ANSWER = 24
VARIANTS = [{'m': 30.5}]


def solve(m=32.5):
    return (2 * m - 17) / 2


def check(m=32.5):
    return next(k for k in range(100) if (k + k + 17) / 2 == m)

