"""ข้อ 7 — 0.4/3.2 = (1/2)³, so t/4 = 3 and it is 12 hours later, 20:00.

``check`` halves the amount every four hours; end is the amount left."""
PARAMS = {'end': 0.4}
ANSWER = 20
VARIANTS = [{'end': 0.8}]


def solve(end=0.4):
    from math import log2
    return 8 + 4 * log2(3.2 / end)


def check(end=0.4):
    hour, amount = 8, 3.2
    while amount > end * 1.0001:
        amount /= 2
        hour += 4
    assert abs(amount - end) < 1e-9
    return hour
