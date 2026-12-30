"""ข้อ 10 — AI and IB are radii, together 32 − 14.

``check`` tries the radii; p is the perimeter."""
PARAMS = {'p': 32}
ANSWER = 18
VARIANTS = [{'p': 36}]


def solve(p=32):
    return p - 14


def check(p=32):
    r = next(r for r in range(8, p) if r + r + 14 == p)
    return 2 * r

