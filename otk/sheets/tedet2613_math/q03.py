"""ข้อ 3 — 4 · 7 + 6.

``check`` numbers all seats; s is the sixth place."""
PARAMS = {'s': 6}
ANSWER = 34
VARIANTS = [{'s': 3}]


def solve(s=6):
    return 4 * 7 + s


def check(s=6):
    seats = [(row, k) for row in 'ABCDE' for k in range(1, 8)]
    return seats.index(('E', s)) + 1

