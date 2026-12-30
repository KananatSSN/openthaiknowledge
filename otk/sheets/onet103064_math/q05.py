"""ข้อ 5 — 12000 + 660 − 10000 = 2660.

``check`` uses thousandths; c is the 12000."""
PARAMS = {'c': 12000}
ANSWER = 2660
VARIANTS = [{'c': 14000}]


def solve(c=12000):
    return round(c * 1.055 - 10000)


def check(c=12000):
    return c * 1055 // 1000 - 10000

