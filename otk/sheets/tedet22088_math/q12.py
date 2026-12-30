"""ข้อ 12 — 5 books cost 700 + 300.

``check`` tries the price; s is the missing money."""
PARAMS = {'s': 700}
ANSWER = 200
VARIANTS = [{'s': 450}]


def solve(s=700):
    return (s + 300) // 5


def check(s=700):
    return next(p for p in range(1, 9999) if 20 * p - s == 15 * p + 300)

