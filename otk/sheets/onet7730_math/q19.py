"""ข้อ 19 — y = 7 and x² = 14² − 7² = 147, so 154.

``check`` works with sine and cosine; n is the 14."""
from math import cos, radians, sin

PARAMS = {'n': 14}
ANSWER = 154
TOL = 1e-09
VARIANTS = [{'n': 10}]


def solve(n=14):
    return 3 * n * n / 4 + n / 2


def check(n=14):
    return (n * cos(radians(30))) ** 2 + n * sin(radians(30))

