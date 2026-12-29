"""ข้อ 24 — b = 4a/3, so 7a/3 = 14: a = 6 and b = 8.

``check`` tries whole a and b."""
from math import hypot

PARAMS = {'dot': 14}
ANSWER = 14
VARIANTS = [{'dot': 7}, {'dot': 21}]


def solve(dot=14):
    a = 3 * dot / 7
    return a + 4 * a / 3


def check(dot=14):
    (a, b), = [(a, b) for a in range(1, 60) for b in range(1, 60)
               if 5 * a - 2 * b == dot and abs(a / hypot(a, b) - 0.6) < 1e-12]
    return a + b
