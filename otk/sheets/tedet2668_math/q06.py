"""ข้อ 6 — 5,700 ÷ 12.

``check`` pays month by month; p is the price."""
PARAMS = {'p': 8200}
ANSWER = 475
VARIANTS = [{'p': 9400}]


def solve(p=8200):
    return (p - 2500) // 12


def check(p=8200):
    return next(v for v in range(1, p) if 2500 + sum([v] * 12) == p)

