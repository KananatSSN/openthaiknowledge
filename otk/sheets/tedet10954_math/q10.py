"""ข้อ 10 — 0 + 1 + … + 6.

``check`` divides many numbers; d is the divisor."""
PARAMS = {'d': 7}
ANSWER = 21
VARIANTS = [{'d': 8}]


def solve(d=7):
    return d * (d - 1) // 2


def check(d=7):
    return sum({x % d for x in range(1, 500)})

