"""ข้อ 9 — BC = 34 − 24 = 10, and D is its middle.

``check`` tries the length; p is the perimeter."""
PARAMS = {'p': 34}
ANSWER = 5
VARIANTS = [{'p': 40}]


def solve(p=34):
    return (p - 2 * 12) // 2


def check(p=34):
    return next(x for x in range(1, 50) if 12 + 12 + x + x == p)

