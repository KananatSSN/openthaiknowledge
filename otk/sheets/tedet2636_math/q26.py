"""ข้อ 26 — 18 + 39.

``check`` starts from a number; a is the 18."""
PARAMS = {'a': 18}
ANSWER = 57
VARIANTS = [{'a': 25}]


def solve(a=18):
    return a + 39


def check(a=18):
    x = 100
    big, small = x + a, x - 39
    return next(d for d in range(200) if small + d == big)

