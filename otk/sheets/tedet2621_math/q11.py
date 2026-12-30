"""ข้อ 11 — 71 − □ > 65 for 1 to 5.

``check`` tries the numbers; b is the 62."""
PARAMS = {'b': 62}
ANSWER = 15
VARIANTS = [{'b': 60}]


def solve(b=62):
    top = 71 - (b + 3) - 1
    return top * (top + 1) // 2


def check(b=62):
    return sum(v for v in range(1, 10) if 71 - v > b + 3)

