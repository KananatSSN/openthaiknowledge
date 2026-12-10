"""ข้อ 5 — at 9.00 the short hand is on 9 and the long hand on 12 (option 1).

The answer is (number the short hand points at or has passed, number the long hand points at). ``check`` turns the time into hand angles."""

PARAMS = {'h': 9, 'm': 0}
ANSWER = (9, 12)
VARIANTS = [{'h': 10}, {'h': 21, 'm': 20}, {'h': 7, 'm': 5}]


def solve(h=9, m=0):
    return (h % 12 or 12, m // 5 or 12)


def check(h=9, m=0):
    long_angle = m * 6
    short_angle = (h % 12) * 30 + m / 2
    return (int(short_angle // 30) or 12, long_angle // 30 or 12)
