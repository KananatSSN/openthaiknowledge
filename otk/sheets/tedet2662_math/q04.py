"""ข้อ 4 — 435 − 169.

``check`` counts up; a is the 435."""
PARAMS = {'a': 435}
ANSWER = 266
VARIANTS = [{'a': 452}]


def solve(a=435):
    return a - 169


def check(a=435):
    return next(v for v in range(1000) if 169 + v == a)

