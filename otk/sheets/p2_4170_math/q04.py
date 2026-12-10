"""ข้อ 4 — at 17.00 the short hand is on 5 and the long hand on 12 (option 3).

The answer is (number the short hand points at or has passed, number the long hand points at). ``check`` turns the time into hand angles."""

PARAMS = {'h': 17, 'm': 0}
ANSWER = (5, 12)
VARIANTS = [{'h': 16}, {'h': 18, 'm': 30}, {'h': 5, 'm': 5}]


def solve(h=17, m=0):
    return (h % 12 or 12, m // 5 or 12)


def check(h=17, m=0):
    long_angle = m * 6
    short_angle = (h % 12) * 30 + m / 2
    return (int(short_angle // 30) or 12, long_angle // 30 or 12)
