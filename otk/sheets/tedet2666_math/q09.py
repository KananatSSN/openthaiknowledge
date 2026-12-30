"""ข้อ 9 — 680 points and one bag.

``check`` changes the points bag by bag; p is the mass of the plastic."""
PARAMS = {'p': 24}
ANSWER = 180
VARIANTS = [{'p': 30}]


def solve(p=24):
    return (15 * p + 10 * 32) % 500


def check(p=24):
    points = sum([15] * p + [10] * 32)
    while points >= 500:
        points -= 500
    return points

