"""ข้อ 1 — 2, 4 and 6, so 2³.

``check`` lists the divisors; m is the 10."""
PARAMS = {'m': 10}
ANSWER = 8
VARIANTS = [{'m': 12}]


def solve(m=10):
    return 2 ** sum(m >= d for d in (2, 4, 6, 12))


def check(m=10):
    n = 0
    for d in range(1, 13):
        n += 12 % d == 0 and d % 2 == 0 and d <= m
    return 2 ** n

