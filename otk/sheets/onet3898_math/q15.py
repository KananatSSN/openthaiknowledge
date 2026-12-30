"""ข้อ 15 — 107 + 100 − 52 = 155.

``check`` sorts the months; s is the value of September."""
PARAMS = {'s': 107}
ANSWER = 155
VARIANTS = [{'s': 90}]


def solve(s=107):
    return 100 + max(s, 95) - 52


def check(s=107):
    v = sorted((22, 30, 40, 60, 95, s, 100))
    return v[-1] + v[-2] - 22 - 30
