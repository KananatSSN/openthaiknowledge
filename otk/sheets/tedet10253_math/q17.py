"""ข้อ 17 — 330, 390 and 420.

``check`` tries the value; h is the height of the first bar in parts above 300."""
PARAMS = {'h': 3}
ANSWER = 420
VARIANTS = [{'h': 4}]


def solve(h=3):
    return 300 + 10 * h + 60 + 30


def check(h=3):
    return next(x for x in range(300, 600, 10) if x - 30 - 60 == 300 + 10 * h)

