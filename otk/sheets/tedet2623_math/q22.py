"""ข้อ 22 — A + x = 13, x + y = 7 and y + A = 10.

``check`` tries the numbers; t is the 13."""
PARAMS = {'t': 13}
ANSWER = 8
VARIANTS = [{'t': 11}]


def solve(t=13):
    return (t + 10 - 7) // 2


def check(t=13):
    return next(a for a in range(50) if (7 - (t - a)) + a == 10)

