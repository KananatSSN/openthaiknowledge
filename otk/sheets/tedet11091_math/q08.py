"""ข้อ 8 — 90 − 50.

``check`` uses the angle beside AC on m; a is the angle at A."""
PARAMS = {'a': 50}
ANSWER = 40
VARIANTS = [{'a': 55}]


def solve(a=50):
    return 180 - 90 - a


def check(a=50):
    # alternate angles: angle ABC equals the angle between AB and m
    return next(b for b in range(1, 90) if b + a == 90)

