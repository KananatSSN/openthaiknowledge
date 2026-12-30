"""ข้อ 3 — 45 − 25.

``check`` tries the numbers; t is the 45."""
PARAMS = {'t': 45}
ANSWER = 20
VARIANTS = [{'t': 52}]


def solve(t=45):
    return t - 16 - 9


def check(t=45):
    return next(c for c in range(t) if 16 + 9 + c == t)

