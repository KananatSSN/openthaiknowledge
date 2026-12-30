"""ข้อ 5 — 3 · 10.

``check`` joins three hoses; m is the 10 m."""
PARAMS = {'m': 10}
ANSWER = 30
VARIANTS = [{'m': 12}]


def solve(m=10):
    return 3 * m


def check(m=10):
    return m + m + m

