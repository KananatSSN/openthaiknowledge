"""ข้อ 30 — The clock shows 15:45.

``check`` reads the mirrored hands; m is the 45 minutes."""
from fractions import Fraction

PARAMS = {'m': 45}
ANSWER = 75
VARIANTS = [{'m': 40}]


def solve(m=45):
    return (15 * 60 + m) - (14 * 60 + 30)


def check(m=45):
    # in the mirror the hands stand at 360° minus their real angle
    long_hand = 360 - 6 * m
    short_hand = 360 - (90 + Fraction(m, 2))
    for t in range(12 * 60, 24 * 60):
        if (6 * t + long_hand) % 360 == 0 and (Fraction(t, 2) + short_hand) % 360 == 0:
            return t - 14 * 60 - 30
    return None
