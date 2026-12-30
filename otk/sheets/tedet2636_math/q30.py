"""ข้อ 30 — A + 25 − 19 + 50 = 90.

``check`` tries the numbers; r is the 90."""
PARAMS = {'r': 90}
ANSWER = 34
VARIANTS = [{'r': 81}]


def solve(r=90):
    return r - 50 + 19 - 25


def check(r=90):
    op = lambda a, b: a + 25 - b + 50
    return next(v for v in range(200) if op(v, 19) == r)
