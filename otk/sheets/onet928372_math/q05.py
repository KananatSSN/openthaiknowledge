"""ข้อ 5 — 200 − 12.75 = 187.25.

``check`` counts in satang; g is the 200."""
PARAMS = {'g': 200}
ANSWER = 187.25
VARIANTS = [{'g': 500}]


def solve(g=200):
    return g - 12.75


def check(g=200):
    s = 100 * g - 12 * 100 - 75
    return s // 100 + s % 100 / 100

