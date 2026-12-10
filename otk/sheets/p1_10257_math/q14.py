"""ข้อ 14 — 12 taken and 8 left means 20 pencils; to leave 14, take 6.

The answer is (taken + left) − want. ``check`` takes pencils one at a time."""

PARAMS = {'taken': 12, 'left': 8, 'want': 14}
ANSWER = 6
VARIANTS = [{'want': 10}, {'taken': 15}, {'taken': 5, 'left': 9, 'want': 3}]


def solve(taken=12, left=8, want=14):
    return taken + left - want


def check(taken=12, left=8, want=14):
    box = taken + left
    k = 0
    while box > want:
        box -= 1
        k += 1
    return k
