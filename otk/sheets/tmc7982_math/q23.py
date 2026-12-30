"""ข้อ 23 — ∠AIB = 90° + 60° = 150°, so AB² = 7 + 21 + 2√147 · (√3/2) = 49.

``check`` builds the triangle and measures C; b2 is BI²."""
from math import acos, cos, pi, sin, sqrt

PARAMS = {'b2': 21}
ANSWER = 7
VARIANTS = [{'b2': 28}]


def solve(b2=21):
    return sqrt(7 + b2 + sqrt(3 * 7 * b2))


def check(b2=21):
    # find ∠AIB for which the triangle with half-angles at A and B has C = 120°
    p, q = sqrt(7), sqrt(b2)

    def angle_c(t):
        B = (q * cos(t), q * sin(t))
        c = sqrt((B[0] - p) ** 2 + B[1] ** 2)
        half_a = acos((p * p + c * c - q * q) / (2 * p * c))
        half_b = acos((q * q + c * c - p * p) / (2 * q * c))
        return pi - 2 * half_a - 2 * half_b, c
    lo, hi = pi / 2 + 1e-9, pi - 1e-9
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if angle_c(t)[0] < 2 * pi / 3 else (lo, t)
    return round(angle_c(lo)[1], 9)
