"""ข้อ 10 — |x − 1| − |x + 1| = 2 for every x ≤ −1, so the interval is [−5, −1].

``check`` tests eighths."""
from math import sqrt

PARAMS = {'c': 1, 'end': 5}
ANSWER = -6
VARIANTS = [{'end': 8}, {'c': 2}]


def solve(c=1, end=5):
    return -end - c


def check(c=1, end=5):
    xs = [k / 8 for k in range(-8 * end, 8 * end + 1)]
    good = [x for x in xs if abs(sqrt(x * x - 2 * c * x + c * c) - sqrt(x * x + 2 * c * x + c * c) - 2 * c) < 1e-9]
    assert len(good) == 8 * (good[-1] - good[0]) + 1
    return good[0] + good[-1]
