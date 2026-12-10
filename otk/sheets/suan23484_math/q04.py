"""ข้อ 4 — 2n cakes are 3 short of 3n, so n = 3 and there are 6 cakes; shared by 4 the remainder is 2.

The answer is the remainder. ``check`` tries class sizes."""

PARAMS = {'a': 2, 'b': 3, 'short': 3, 'k': 4}
ANSWER = 2
VARIANTS = [{'k': 5}, {'short': 5}, {'a': 3, 'b': 4, 'short': 4}]


def solve(a=2, b=3, short=3, k=4):
    n = short // (b - a)
    return (a * n) % k


def check(a=2, b=3, short=3, k=4):
    n = next(n for n in range(1, 16) if a * n == b * n - short)
    return a * n - (a * n // k) * k
