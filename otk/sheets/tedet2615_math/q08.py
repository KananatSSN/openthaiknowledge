"""ข้อ 8 — 1000 − 375.

``check`` saves week by week; w is the 3 weeks."""
PARAMS = {'w': 3}
ANSWER = 625
VARIANTS = [{'w': 5}]


def solve(w=3):
    return 1000 - 125 * w


def check(w=3):
    left = 1000
    for _ in range(w):
        left -= 125
    return left

