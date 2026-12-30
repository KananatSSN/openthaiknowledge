"""ข้อ 13 — The middle bottle holds 70 ml, the smallest 30 ml less.

``check`` tries the smallest amount; t is the total."""
PARAMS = {'t': 490}
ANSWER = 40
VARIANTS = [{'t': 560}]


def solve(t=490):
    return t // 7 - 3 * 10


def check(t=490):
    return next(v for v in range(t) if sum(range(v, v + 70, 10)) == t)

