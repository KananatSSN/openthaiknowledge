"""ข้อ 27 — 15 minutes more every hour.

``check`` lets both clocks run; h is the 22 o'clock."""
PARAMS = {'h': 22}
ANSWER = 150
VARIANTS = [{'h': 18}]


def solve(h=22):
    return (10 + 5) * (h - 12)


def check(h=22):
    fast = slow = 12 * 60
    for _ in range(12, h):
        fast += 60 + 10
        slow += 60 - 5
    return fast - slow

