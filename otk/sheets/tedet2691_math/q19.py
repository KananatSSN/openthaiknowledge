"""ข้อ 19 — 96 + 97.

``check`` tries the pages; s is the sum."""
PARAMS = {'s': 193}
ANSWER = 97
VARIANTS = [{'s': 177}]


def solve(s=193):
    return (s + 1) // 2


def check(s=193):
    return next(p + 1 for p in range(2, s, 2) if p + p + 1 == s)

