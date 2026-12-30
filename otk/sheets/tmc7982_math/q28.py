"""ข้อ 28 — a = √20 − 4 and b = √19 − 4 give a² = 4 − 8a, b² = 3 − 8b, so 3a² − 4b² = −8(3a − 4b) and the value is 8.

``check`` evaluates the decimals; f is the common whole part, with a = {√(f² + 4)} and b = {√(f² + 3)}."""
from math import floor, sqrt

PARAMS = {'f': 4}
ANSWER = 8
VARIANTS = [{'f': 6}]


def solve(f=4):
    return 2 * f


def check(f=4):
    a, b = sqrt(f * f + 4), sqrt(f * f + 3)
    a, b = a - floor(a), b - floor(b)
    return round(abs((3 * a * a - 4 * b * b) / (3 * a - 4 * b)), 7)
