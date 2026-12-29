"""ข้อ 25 — the number is (3⁴ − 2³)⁵.

``check`` searches for the whole fifth root of the printed sum."""
PARAMS = {'p': 3}                               # the base that is 3 on the paper
ANSWER = 73
VARIANTS = [{'p': 2}, {'p': 5}]


def solve(p=3):
    return p ** 4 - 2 ** 3


def check(p=3):
    n = p ** 20 - 5 * p ** 16 * 2 ** 3 + 5 * p ** 12 * 2 ** 7 - 5 * p ** 8 * 2 ** 10 + 5 * p ** 4 * 2 ** 12 - 2 ** 15
    return next(k for k in range(1000) if k ** 5 == n)
