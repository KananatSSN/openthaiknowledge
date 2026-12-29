"""ข้อ 26 — 96/3 · 4 = 128 trees.

Ratio p : q with ``n`` of the first kind. ``check`` plants group by group."""

PARAMS = {'p': 3, 'q': 4, 'n': 96}
ANSWER = 128
VARIANTS = [{'n': 60}, {'q': 5}, {'p': 6, 'q': 7}]


def solve(p=3, q=4, n=96):
    return n / p * q


def check(p=3, q=4, n=96):
    first = second = 0
    while first < n:
        first, second = first + p, second + q
    return second
