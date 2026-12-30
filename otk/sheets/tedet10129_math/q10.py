"""ข้อ 10 — 21 boys and 24 girls.

``check`` tries the number of boys; p is the number of girls at table tennis."""
PARAMS = {'p': 12}
ANSWER = 3
VARIANTS = [{'p': 14}]


def solve(p=12):
    return abs(14 + 19 - p - 2 * p)


def check(p=12):
    return next(abs(b - p - p) for b in range(99) if b + p == 14 + 19)

