"""ข้อ 6 — 180 − (90 − 43) − 50.

``check`` tries the angles; a is the 43."""
PARAMS = {'a': 43}
ANSWER = 83
VARIANTS = [{'a': 35}]


def solve(a=43):
    return 180 - (90 - a) - 50


def check(a=43):
    base = next(b for b in range(90) if a + b + 90 == 180)
    return next(x for x in range(180) if base + x + 50 == 180)

