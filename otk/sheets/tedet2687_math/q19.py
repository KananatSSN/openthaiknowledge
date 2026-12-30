"""ข้อ 19 — 6 + r + (6 + r − 2) = 20.

``check`` tries the radii; p is the perimeter."""
PARAMS = {'p': 20}
ANSWER = 5
VARIANTS = [{'p': 24}]


def solve(p=20):
    return (p - 6 - 6 + 2) // 2


def check(p=20):
    return next(r for r in range(1, p) if 6 + r + (6 + r - 2) == p)

