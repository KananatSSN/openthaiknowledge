"""ข้อ 2 — 5200 g for 8 books.

``check`` tries the mass; t is the total in grams."""
PARAMS = {'t': 6450}
ANSWER = 650
VARIANTS = [{'t': 7250}]


def solve(t=6450):
    return (t - 1250) // 8


def check(t=6450):
    return next(m for m in range(1, 5000) if 1250 + sum([m] * 8) == t)

