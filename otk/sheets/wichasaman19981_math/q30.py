"""ข้อ 30 — 22% of the straight cut is 55 pairs (250 in all), 34% of the flared cut is 68 (200), leaving 150.

The chart gives M 36% and L 14% (straight) and M 34% (flared). ``check`` tries whole numbers."""

PARAMS = {'total': 600, 'gap': 55, 'flared_m': 68}
ANSWER = 150
VARIANTS = [{'total': 700}, {'gap': 44}, {'gap': 66, 'flared_m': 85, 'total': 900}]


def solve(total=600, gap=55, flared_m=68):
    return total - gap * 100 / (36 - 14) - flared_m * 100 / 34


def check(total=600, gap=55, flared_m=68):
    straight = next(n for n in range(total + 1) if 36 * n - 14 * n == 100 * gap)
    flared = next(n for n in range(total + 1) if 34 * n == 100 * flared_m)
    return total - straight - flared
