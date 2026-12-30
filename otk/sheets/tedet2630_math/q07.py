"""ข้อ 7 — 375 − 278.

``check`` looks for the distances on the number line; a is the 512."""
PARAMS = {'a': 512}
ANSWER = 97
VARIANTS = [{'a': 520}]


def solve(a=512):
    return abs(abs(a - 137) - abs(706 - 428))


def check(a=512):
    gap = lambda x, y: next(d for d in range(1000) if min(x, y) + d == max(x, y))
    return gap(gap(a, 137), gap(706, 428))

