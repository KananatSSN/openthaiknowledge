"""ข้อ 1 — 73 − 40.

``check`` goes step by step; n is the first number."""
PARAMS = {'n': 73}
ANSWER = 33
VARIANTS = [{'n': 75}]


def solve(n=73):
    return n - (60 // 3) * 2


def check(n=73):
    third = next(x for x in range(61) if x + x + x == 60)
    return n - third - third

