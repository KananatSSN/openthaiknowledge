"""ข้อ 64 — 9 = 15m + 5c and 32 = 55m + 15c give y = 0.5x + 0.3, so x = 8 predicts 43,000 baht.

``check`` minimises the sum of squares by steps; pay is the salary in units of 10,000 baht."""
PARAMS = {'pay': 8}
ANSWER = 43000
VARIANTS = [{'pay': 10}]


def solve(pay=8):
    m = (5 * 32 - 15 * 9) / (5 * 55 - 15 * 15)
    return round(10000 * (m * pay + (9 - 15 * m) / 5), 6)


def check(pay=8):
    data = ((1, 1), (2, 1), (3, 2), (4, 2), (5, 3))
    m = c = 0.0
    for _ in range(20000):
        m -= 0.01 * sum((m * x + c - y) * x for x, y in data)
        c -= 0.01 * sum(m * x + c - y for x, y in data)
    return round(10000 * (m * pay + c), 3)
