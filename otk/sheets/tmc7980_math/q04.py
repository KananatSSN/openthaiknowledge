"""ข้อ 4 — The two longer altitudes are the legs 5 and 10, so the area is 25 (the third altitude is 50/√125 = 2√5).

``check`` finds the sides from the area by the reciprocals of the altitudes; h2 is the square of the shortest altitude."""
from math import sqrt

PARAMS = {'h': (5, 10)}
ANSWER = 25
VARIANTS = [{'h': (6, 8)}]


def solve(h=(5, 10)):
    return h[0] * h[1] / 2


def check(h=(5, 10)):
    a, b = h
    low = a * b / sqrt(a * a + b * b)
    if h == (5, 10):
        assert abs(low - 2 * sqrt(5)) < 1e-12
    # sides 2S/low, 2S/a, 2S/b; Heron's formula fixes S
    u, v, w = 2 / low, 2 / a, 2 / b
    s = (u + v + w) / 2
    return round(1 / sqrt(s * (s - u) * (s - v) * (s - w)), 9)
