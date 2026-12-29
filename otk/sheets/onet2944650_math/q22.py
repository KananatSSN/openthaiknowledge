"""ข้อ 22 — P/6 − P/8 = 500 gives P = 12,000, and P/10 = 1,200.

``check`` tries prices."""
PARAMS = {'more': 500}
ANSWER = 1200
VARIANTS = [{'more': 1000}]


def solve(more=500):
    return 24 * more / 10


def check(more=500):
    price = next(p for p in range(24, 10 ** 6, 24) if p // 6 - p // 8 == more)
    return price / 10
