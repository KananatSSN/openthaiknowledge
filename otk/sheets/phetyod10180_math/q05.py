"""ข้อ 5 — The ten cosines are half of all the 21st roots of 1 except 1 itself: −1/2.

``check`` adds them."""
from math import cos, pi, sin

PARAMS = {'n': 10}
ANSWER = -0.5
VARIANTS = [{'n': 20}]


def solve(n=10):
    a = pi / 21
    return sin((2 * n + 1) * a) / (2 * sin(a)) - 0.5


def check(n=10):
    return sum(cos(2 * k * pi / 21) for k in range(1, n + 1))
