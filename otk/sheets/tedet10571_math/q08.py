"""ข้อ 8 — Team A has 14 persons, so b = 3; the mean 36 gives a = 4.

``check`` tries the digits and numbers; s is the 7 of 1/7."""
from statistics import mean

PARAMS = {'s': 7}
ANSWER = 7
VARIANTS = [{'s': 8}]


def solve(s=7):
    return 4 + 2 * s - 11


def check(s=7):
    A3 = (32, 34, 35, 36, 38)
    a = next(a for a in range(10) if mean((30 + a, 35, 36, 39)) == mean(A3) + 1)
    b = next(b for b in range(60) if 2 * s == 4 + len(A3) + b + 2)
    return a + b

