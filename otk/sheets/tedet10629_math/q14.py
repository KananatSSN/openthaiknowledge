"""ข้อ 14 — 120 − 41.

``check`` packs until the limit; w is the empty bag."""
PARAMS = {'w': 13}
ANSWER = 79
VARIANTS = [{'w': 15}]


def solve(w=13):
    return 12 * 10 - w - 9 - 12 - 7


def check(w=13):
    bag, more = w + 9 + 12 + 7, 0
    while bag < 120:
        bag += 1
        more += 1
    return more

