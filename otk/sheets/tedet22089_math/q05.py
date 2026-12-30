"""ข้อ 5 — AB = BC and AD = DC.

``check`` tries the side; p is the perimeter."""
PARAMS = {'p': 40}
ANSWER = 9
VARIANTS = [{'p': 42}]


def solve(p=40):
    return p // 2 - 11


def check(p=40):
    return next(x for x in range(1, p) if 11 + 11 + x + x == p)

