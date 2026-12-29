"""ข้อ 34 — 32 children like something, so 25 + 10 − 32 = 3 like both.

``check`` tries every overlap."""

PARAMS = {'n': 40, 'vanilla': 25, 'orange': 10, 'none': 8}
ANSWER = 3
VARIANTS = [{'none': 12}, {'vanilla': 28}, {'n': 50, 'orange': 24, 'none': 5}]


def solve(n=40, vanilla=25, orange=10, none=8):
    return vanilla + orange - (n - none)


def check(n=40, vanilla=25, orange=10, none=8):
    both, = [b for b in range(orange + 1) if (vanilla - b) + b + (orange - b) + none == n]
    return both
