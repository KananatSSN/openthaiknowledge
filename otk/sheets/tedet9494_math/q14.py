"""ข้อ 14 — 24 and 60.

``check`` puts down the bins; n is the way around."""
PARAMS = {'n': 1560}
ANSWER = 36
VARIANTS = [{'n': 1820}]


def solve(n=1560):
    return n // 26 - n // 65


def check(n=1560):
    return len(range(0, n, 26)) - len(range(0, n, 65))

