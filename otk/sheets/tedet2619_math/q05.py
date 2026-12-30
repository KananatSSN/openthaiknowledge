"""ข้อ 5 — 35 − 18.

``check`` gives the bananas away one by one; n is the 18."""
PARAMS = {'n': 18}
ANSWER = 17
VARIANTS = [{'n': 21}]


def solve(n=18):
    return 35 - n


def check(n=18):
    left = 35
    for _ in range(n):
        left -= 1
    return left

