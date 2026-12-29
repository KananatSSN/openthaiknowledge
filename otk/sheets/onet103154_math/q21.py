"""ข้อ 21 — w(2w + 3) = 65 gives w = 5 and length 13, so the fence is 2(5 + 13) = 36 วา.

``check`` tries whole widths."""
import math

PARAMS = {'area': 65, 'times': 2, 'more': 3}
ANSWER = 36
VARIANTS = [{'area': 27}, {'area': 44}, {'area': 40, 'times': 1}]


def solve(area=65, times=2, more=3):
    w = (-more + math.sqrt(more * more + 4 * times * area)) / (2 * times)
    return 2 * (w + times * w + more)


def check(area=65, times=2, more=3):
    w = next(w for w in range(1, area + 1) if w * (times * w + more) == area)
    return 2 * (w + area // w)
