"""ข้อ 10 — 129 + 200 + 303.

``check`` tests every number; h is the 456."""
PARAMS = {'h': 456}
ANSWER = 632
VARIANTS = [{'h': 457}]


def solve(h=456):
    return sum(v for v in (99, 102, 129, 200, 303, 333, 400, 433) if 225 < v + 123 < h)


def check(h=456):
    fit = set(range(226 - 123, h - 123))
    return sum(fit & {99, 102, 129, 200, 303, 333, 400, 433})

