"""ข้อ 20 — One truck takes 9 m³, so 6 trucks.

``check`` fills truck by truck; s is the 54."""
from math import ceil

PARAMS = {'s': 54}
ANSWER = 6
VARIANTS = [{'s': 72}]


def solve(s=54):
    return ceil(s / 9)


def check(s=54):
    k = 0
    while s > 0:
        s, k = s - 2 * 3 * 1.5, k + 1
    return k
