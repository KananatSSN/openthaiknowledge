"""ข้อ 9 — 52 yellow boxes and 7 green ones.

``check`` tries the numbers of yellow boxes; b is the number of balls."""
PARAMS = {'b': 52700}
ANSWER = 59
VARIANTS = [{'b': 63800}]


def solve(b=52700):
    return b // 1000 + b % 1000 // 100


def check(b=52700):
    return min(y + (b - 1000 * y) // 100 for y in range(b // 1000 + 1))

