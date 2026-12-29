"""ข้อ 18 — equal distances give k = −2 (h = 6) or h = −1/2; only (6, −2) is whole, and r = 13/√5.

``check`` tries whole points on the line."""
from math import sqrt

PARAMS = {'m': 6}
ANSWER = 5.813776741499453
VARIANTS = [{'m': 4}, {'m': 10}]


def solve(m=6):
    h = (m + 6) / 2
    return abs(2 * h + 2 - 1) / sqrt(5)


def check(m=6):
    found = [(h, k) for h in range(-200, 201) for k in range(-200, 201)
             if 2 * h + 3 * k == m and abs(2 * h - k - 1) == abs(2 * h + k + 3)]
    (h, k), = found
    return sqrt((2 * h - k - 1) ** 2 / 5)
