"""ข้อ 3 — at 15.00 the short hand is on 3 and the long hand on 12 (option 1).

The answer is (number the short hand points at or has passed, number the long hand points at). ``check`` turns the time into hand angles."""

PARAMS = {'h': 15, 'm': 0}
ANSWER = (3, 12)
VARIANTS = [{'h': 16}, {'h': 9}, {'h': 13, 'm': 30}]


def solve(h=15, m=0):
    return (h % 12 or 12, m // 5 or 12)


def check(h=15, m=0):
    long_angle = m * 6
    short_angle = (h % 12) * 30 + m / 2
    return (int(short_angle // 30) or 12, long_angle // 30 or 12)
