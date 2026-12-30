"""ข้อ 5 — 1800 litres are left.

``check`` fills tank after tank; w is the waste water in litres."""
PARAMS = {'w': 4500}
ANSWER = 3
VARIANTS = [{'w': 6000}]


def solve(w=4500):
    return -(-w * 2 // 5 // 600)


def check(w=4500):
    left, tanks = w - 3 * (w // 5), 0
    while left > 0:
        left, tanks = left - 600, tanks + 1
    return tanks

