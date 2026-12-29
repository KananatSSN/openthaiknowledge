"""ข้อ 23 — 50 + 48 + 46 + … + 2 = 25 · 26 = 650 inches.

``check`` moves the robot second by second."""

PARAMS = {'start': 50, 'less': 2}
ANSWER = 650
VARIANTS = [{'start': 48}, {'start': 60, 'less': 3}, {'start': 100, 'less': 10}]


def solve(start=50, less=2):
    n = start // less
    return n * (start + less) // 2


def check(start=50, less=2):
    way = 0
    while start > 0:
        way, start = way + start, start - less
    return way
