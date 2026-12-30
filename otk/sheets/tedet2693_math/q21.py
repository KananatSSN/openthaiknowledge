"""ข้อ 21 — 176, 88 + 88, 44 + 44, 22 + 22 make 484, then 11 up and 5 down.

``check`` follows the ball metre by metre; w is the way."""
PARAMS = {'w': 500}
ANSWER = 6
VARIANTS = [{'w': 480}]


def solve(w=500):
    left, h = w - 176, 88
    while left > 2 * h:
        left, h = left - 2 * h, h // 2
    return min(left, 2 * h - left)


def check(w=500):
    place, step, top = 176, -1, 176
    for _ in range(w):
        place += step
        if place == 0:
            step, top = 1, top // 2
        elif place == top:
            step = -1
    return place

