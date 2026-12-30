"""ข้อ 9 — 410 baht in all, 160 for the drinks.

``check`` tries the price of the gyoza; c is the change."""
PARAMS = {'c': 40}
ANSWER = 90
VARIANTS = [{'c': 60}]


def solve(c=40):
    paid = 4 * 100 + 50 - c
    return abs(paid - 2 * (100 + 60))


def check(c=40):
    g = next(g for g in range(500) if 180 + g + 100 + 60 + c == 450)
    return abs(180 + g - 100 - 60)

