"""ข้อ 15 — the lines are 3x − 4y − 5 = 0 and 3x − 4y + 15 = 0: centre (0, 5/4), radius 2, a² = 4 − 1.

``check`` halves for the centre between the two lines."""
from math import sqrt

PARAMS = {'c': 5}                               # x + ky + c = 0
ANSWER = 1.7320508075688772
VARIANTS = [{'c': 15}, {'c': 25 / 3}]


def solve(c=5):
    y, r = (3 * c - 5) / 8, (3 * c + 5) / 10
    return sqrt(r * r - (y - 0.25) ** 2)


def check(c=5):
    lo, hi = -5 / 4, 3 * c / 4                  # where the lines meet the Y axis
    for _ in range(200):
        y = (lo + hi) / 2
        near, far = abs(-4 * y - 5) / 5, abs(-4 * y + 3 * c) / 5
        lo, hi = (y, hi) if near < far else (lo, y)
    return sqrt((abs(-4 * lo - 5) / 5) ** 2 - (lo - 0.25) ** 2)
