"""ข้อ 1 — 680 − 483.

``check`` sells step by step; a is the 296."""
PARAMS = {'a': 296}
ANSWER = 197
VARIANTS = [{'a': 312}]


def solve(a=296):
    return 680 - (a + 187)


def check(a=296):
    left = 680
    for v in (a, 187):
        left -= v
    return left

