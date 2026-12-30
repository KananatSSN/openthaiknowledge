"""ข้อ 25 — The water loses half of a cylinder 16 cm high.

``check`` adds thin columns below the tilted surface; h is the 24 cm."""
from math import sqrt

PARAMS = {'h': 24}
ANSWER = 16
VARIANTS = [{'h': 30}]


def solve(h=24):
    return h - 8


def check(h=24):
    n = 2000
    water = base = 0.0
    for k in range(n):
        x = -8 + 16 * (k + 0.5) / n
        chord = 2 * sqrt(64 - x * x)
        base += chord
        water += chord * (h - 8 - x)             # the surface runs down from one rim at 45°
    return round(water / base, 6)

