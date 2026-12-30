"""ข้อ 8 — 421 − 267.

``check`` counts up from last year; n is the 421."""
PARAMS = {'n': 421}
ANSWER = 154
VARIANTS = [{'n': 398}]


def solve(n=421):
    return n - 267


def check(n=421):
    return next(v for v in range(1000) if 267 + v == n)

