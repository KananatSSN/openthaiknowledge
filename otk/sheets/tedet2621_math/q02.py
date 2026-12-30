"""ข้อ 2 — 518 + 134.

``check`` goes back from the result; a is the 970."""
PARAMS = {'a': 970}
ANSWER = 652
VARIANTS = [{'a': 830}]


def solve(a=970):
    return a - 452 + 134


def check(a=970):
    return next(b for b in range(1000) if b - 134 + 452 == a)

