"""ข้อ 7 — 5 · 15 − 56.

``check`` tries the age; a lists the ages."""
PARAMS = {'a': (13, 15, 12, 16)}
ANSWER = 19
VARIANTS = [{'a': (13, 15, 12, 20)}]


def solve(a=(13, 15, 12, 16)):
    return (sum(a) // 4 + 1) * 5 - sum(a)


def check(a=(13, 15, 12, 16)):
    return next(x for x in range(1, 99) if 4 * (sum(a) + x) == 5 * (sum(a) + 4))

