"""ข้อ 4 — 3,600 g a day.

``check`` adds up day by day; d is the number of days."""
PARAMS = {'d': 5}
ANSWER = 18
VARIANTS = [{'d': 10}]


def solve(d=5):
    return 150 * 24 * d // 1000


def check(d=5):
    grams = 0
    for _ in range(d):
        for _ in range(24):
            grams += 150
    return grams / 1000

