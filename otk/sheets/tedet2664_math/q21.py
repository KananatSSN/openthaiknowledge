"""ข้อ 21 — More than 640 − 76.

``check`` tries the numbers; a is the 76."""
PARAMS = {'a': 76}
ANSWER = 565
VARIANTS = [{'a': 98}]


def solve(a=76):
    return 275 + 365 - a + 1


def check(a=76):
    return next(v for v in range(1, 1000) if 275 + 365 < a + v)

