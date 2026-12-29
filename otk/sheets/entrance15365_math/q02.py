"""ข้อ 2 — k and 90 − k have the same sign, so their squares pair to ±1 and cancel; −sin²45° + sin²90° is left.

``check`` adds the terms up."""
from math import cos, pi, sin

PARAMS = {'last': 90}
ANSWER = 0.5
VARIANTS = [{'last': 180}, {'last': 88}]


def solve(last=90):
    # sin²k = (1 − cos 2k)/2; the alternating cosines add to a closed form
    from_ = (-1) ** last
    ones = (from_ - 1) / 2
    d = pi / 180
    # Σ (−1)^k cos 2kd, k = 1…last
    cosines = (from_ * cos((2 * last + 1) * d) / cos(d) - 1) / 2
    return (ones - cosines) / 2


def check(last=90):
    return round(sum((-1) ** k * sin(k * pi / 180) ** 2 for k in range(1, last + 1)), 12)
