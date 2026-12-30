"""ข้อ 15 — The youngest is 16 − 5 = 11: 92/7 = 13.14.

``check`` tries the ages; r is the 5."""
from statistics import mean

PARAMS = {'r': 5}
ANSWER = 13.14
VARIANTS = [{'r': 6}]


def solve(r=5):
    return round((81 + 16 - r) / 7, 2)


def check(r=5):
    v = [13, 12, 14, 16, 13, 13]
    x = next(k for k in range(1, 13) if max(v) - k == r)
    return round(mean([*v, x]), 2)

