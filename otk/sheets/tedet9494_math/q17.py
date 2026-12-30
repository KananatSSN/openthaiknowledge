"""ข้อ 17 — Half a degree a minute.

``check`` goes hour mark by hour mark; h is the time in half hours at the end."""
from fractions import Fraction

PARAMS = {'h': 38}
ANSWER = 165
VARIANTS = [{'h': 36}]


def solve(h=38):
    return Fraction(60 * Fraction(h, 2) - (13 * 60 + 30), 2)


def check(h=38):
    angle = 0
    for _ in range(27, h):
        angle += 15
    return angle

