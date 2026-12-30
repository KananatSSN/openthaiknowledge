"""ข้อ 27 — 900 − 6³.

``check`` looks at every number; d is the number of faces."""
PARAMS = {'d': 6}
ANSWER = 684
VARIANTS = [{'d': 8}]


def solve(d=6):
    return 900 - d ** 3


def check(d=6):
    return sum(any(not 1 <= int(c) <= d for c in str(n)) for n in range(100, 1000))

