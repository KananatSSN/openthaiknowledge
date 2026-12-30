"""ข้อ 22 — 9,750 ÷ 50.

``check`` counts by hundreds; m is the money."""
PARAMS = {'m': 9750}
ANSWER = 195
VARIANTS = [{'m': 8650}]


def solve(m=9750):
    return m // 50


def check(m=9750):
    return 2 * (m // 100) + (m % 100 == 50)

