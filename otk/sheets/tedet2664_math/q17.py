"""ข้อ 17 — 24 ÷ 4.

``check`` tries the sides; u is the 24."""
PARAMS = {'u': 24}
ANSWER = 6
VARIANTS = [{'u': 36}]


def solve(u=24):
    return u // 4


def check(u=24):
    return next(s for s in range(1, 100) if s + s + s + s == u)

