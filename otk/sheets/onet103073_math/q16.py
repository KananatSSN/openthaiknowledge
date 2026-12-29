"""ข้อ 16 — 4·2ᵃ + b = 0 and 2ᵃ + b = −1.5 give 2ᵃ = 1/2: a = −1, b = −2 and a + b = −3.

``check`` halves an interval for a."""
import math

PARAMS = {'root': 2, 'cut': -1.5}
ANSWER = -3
VARIANTS = [{'cut': -6}, {'root': 1, 'cut': -4}, {'root': 3, 'cut': -14}]


def solve(root=2, cut=-1.5):
    power = -cut / (2 ** root - 1)
    return math.log2(power) + cut - power


def check(root=2, cut=-1.5):
    lo, hi = -40.0, 40.0
    for _ in range(200):
        a = (lo + hi) / 2
        b = cut - 2 ** a                                   # through (0, cut)
        lo, hi = (a, hi) if 2 ** (root + a) + b < 0 else (lo, a)
    return round(lo + cut - 2 ** lo, 10)
