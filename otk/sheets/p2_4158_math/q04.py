"""ข้อ 4 — at noon both hands are on 12 (option 3).

The answer is (number the short hand points at or has passed, number the long hand points at). ``check`` turns the time into hand angles."""

PARAMS = {'h': 12, 'm': 0}
ANSWER = (12, 12)
VARIANTS = [{'h': 1}, {'h': 0, 'm': 15}, {'h': 6, 'm': 45}]


def solve(h=12, m=0):
    return (h % 12 or 12, m // 5 or 12)


def check(h=12, m=0):
    long_angle = m * 6
    short_angle = (h % 12) * 30 + m / 2
    return (int(short_angle // 30) or 12, long_angle // 30 or 12)
