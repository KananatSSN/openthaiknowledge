"""ข้อ 18 — Travelling is 100 − 92 = 8 %, so the whole is 960/0.08 = 12000.

``check`` tries the totals; t is the 960."""
PARAMS = {'t': 960}
ANSWER = 12000
VARIANTS = [{'t': 720}]


def solve(t=960):
    return t * 100 // (100 - 40 - 22 - 18 - 12)


def check(t=960):
    return next(n for n in range(100, 10 ** 5, 100) if n - n * 40 // 100 - n * 22 // 100 - n * 18 // 100 - n * 12 // 100 == t)

