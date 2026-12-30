"""ข้อ 15 — 25.689 − 24 − 0.18 − 0.009 = 1.5.

``check`` tries the numbers; w is the number of ones."""
PARAMS = {'w': 24}
ANSWER = 15
VARIANTS = [{'w': 23}]


def solve(w=24):
    return (25689 - 1000 * w - 10 * 18 - 9) // 100


def check(w=24):
    return next(n for n in range(300) if 1000 * w + 100 * n + 180 + 9 == 25689)

