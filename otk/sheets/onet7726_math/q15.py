"""ข้อ 15 — 8 · 58.2 − 7 · 56.5 = 70.1.

``check`` balances the differences from 58.2; m is the 58.2."""
PARAMS = {'m': 58.2}
ANSWER = 70.1
TOL = 1e-09
VARIANTS = [{'m': 57.5}]


def solve(m=58.2):
    return round(8 * m - 7 * 56.5, 6)


def check(m=58.2):
    return round(m + 7 * (m - 56.5), 6)

