"""ข้อ 7 — The long hand at the 6 means 30 minutes.

``check`` turns the hand; h is the number it shows."""
PARAMS = {'h': 6}
ANSWER = 30
VARIANTS = [{'h': 8}]


def solve(h=6):
    return 5 * h


def check(h=6):
    return next(m for m in range(60) if 6 * m == 30 * h)

