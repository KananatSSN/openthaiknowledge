"""ข้อ 19 — 32 − 8 = 24 like at least one drink, so 24 − 16 = 8 like tea only.

``check`` tries every size of the overlap."""
PARAMS = {'total': 32, 'tea': 18, 'coffee': 16, 'neither': 8}
ANSWER = 8
VARIANTS = [{'neither': 6}, {'total': 40, 'tea': 25}]


def solve(total=32, tea=18, coffee=16, neither=8):
    return total - neither - coffee


def check(total=32, tea=18, coffee=16, neither=8):
    return next(tea - both for both in range(min(tea, coffee) + 1)
                if (tea - both) + both + (coffee - both) + neither == total)
