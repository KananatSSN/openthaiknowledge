"""ข้อ 9 — Three bacteria are where one bacterium is after 4 minutes, so 4 of the 120 minutes are saved.

``check`` counts the bacteria step by step."""
PARAMS = {'start': 3}
ANSWER = 116
VARIANTS = [{'start': 9}]


def solve(start=3):
    minutes = 120
    while start > 1:
        start, minutes = start // 3, minutes - 4
    return minutes


def check(start=3):
    full, t = 3 ** (120 // 4), 0
    while start < full:
        start, t = 3 * start, t + 4
    return t
