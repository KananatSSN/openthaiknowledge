"""ข้อ 13 — Bought for 420/1.4 = 300, which is 60 % of 500.

``check`` tries the prices on the tag; s is the 420."""
PARAMS = {'s': 420}
ANSWER = 500
VARIANTS = [{'s': 630}]


def solve(s=420):
    return round(s / 1.4 / 0.6)


def check(s=420):
    return next(p for p in range(5, 5000, 5) if p * 60 * 140 == s * 10000)

