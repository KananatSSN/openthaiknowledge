"""ข้อ 7 — 5 · 92 − (88 + 95 + 90 + 89).

``check`` balances the differences from the mean; m is the mean."""
PARAMS = {'m': 92}
ANSWER = 98
VARIANTS = [{'m': 91}]


def solve(m=92):
    return 5 * m - (88 + 95 + 90 + 89)


def check(m=92):
    return m + sum(m - x for x in (88, 95, 90, 89))

