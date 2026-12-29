"""ข้อ 18 — 25 − 2x + 1 = 30 gives x = −2 and y² = 21.

``check`` tries tenths for x."""
from math import sqrt

PARAMS = {'d2': 30}                             # |z − 1|²
ANSWER = 4.58257569495584                       # the positive one; the other is its negative
VARIANTS = [{'d2': 32}, {'d2': 20}]


def solve(d2=30):
    x = (26 - d2) / 2
    return sqrt(25 - x * x)


def check(d2=30):
    for k in range(-50, 51):
        y = sqrt(25 - (k / 10) ** 2)
        if abs(abs(complex(k / 10, y) - 1) ** 2 - d2) < 1e-9:
            return y
