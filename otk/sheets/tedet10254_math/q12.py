"""ข้อ 12 — 9 · 50 − 2.

``check`` writes the groups; n is the group."""
PARAMS = {'n': 50}
ANSWER = 448
VARIANTS = [{'n': 40}]


def solve(n=50):
    return 9 * n - 2


def check(n=50):
    return list(range(1, 9999, 3))[:3 * n][-1]

