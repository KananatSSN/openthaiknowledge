"""ข้อ 29 — Nine spiders would have 72 legs, 10 too many.

``check`` tries the numbers; t is the 62 legs."""
PARAMS = {'t': 62}
ANSWER = 5
VARIANTS = [{'t': 58}]


def solve(t=62):
    return (9 * 8 - t) // 2


def check(t=62):
    return next(x for x in range(10) if 6 * x + 8 * (9 - x) == t)

