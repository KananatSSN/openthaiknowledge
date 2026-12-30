"""ข้อ 15 — 42 is 3 of 23 parts.

``check`` tries the total; m is the number of marked beetles."""
PARAMS = {'m': 42}
ANSWER = 322
VARIANTS = [{'m': 36}]


def solve(m=42):
    return m // 3 * 23


def check(m=42):
    return next(n for n in range(m, 9999) if 20 * m == 3 * (n - m))

