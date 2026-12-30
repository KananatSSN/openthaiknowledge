"""ข้อ 11 — 874 − 160 − 14 = 700.

``check`` tries the numbers of hundreds; t is the 16 tens."""
PARAMS = {'t': 16}
ANSWER = 7
VARIANTS = [{'t': 26}]


def solve(t=16):
    return (874 - 10 * t - 14) // 100


def check(t=16):
    return next(h for h in range(10) if 100 * h + 10 * t + 14 == 874)

