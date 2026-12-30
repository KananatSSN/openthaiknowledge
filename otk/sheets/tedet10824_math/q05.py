"""ข้อ 5 — AC = 3 lies between the height 2 and AB = 4, so there are two triangles.

``check`` solves for BC; c is the 3 cm."""
from math import cos, radians, sqrt

PARAMS = {'c': 3}
ANSWER = 2
VARIANTS = [{'c': 5}]


def solve(c=3):
    return 0 if 2 * c < 4 else 1 if 2 * c == 4 or c >= 4 else 2


def check(c=3):
    # x² − 2·4·cos30°·x + 16 − c² = 0
    m = 4 * cos(radians(30))
    d = m * m - 16 + c * c
    return len({round(x, 9) for x in (m - sqrt(d), m + sqrt(d)) if x > 1e-9}) if d >= 0 else 0

