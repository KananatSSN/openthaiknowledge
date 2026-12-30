"""ข้อ 3 — 50 − 32.

``check`` fills up; t is the total."""
PARAMS = {'t': 50}
ANSWER = 18
VARIANTS = [{'t': 52}]


def solve(t=50):
    return t - 12 - 14 - 6


def check(t=50):
    return next(x for x in range(t) if 12 + 14 + 6 + x == t)

