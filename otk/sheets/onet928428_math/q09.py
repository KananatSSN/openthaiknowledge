"""ข้อ 9 — The side is 6, so the height is √(5² − 3²) = 4 and the volume 36 · 4/3 = 48.

``check`` adds thin layers; slant is the 5."""
from math import sqrt

PARAMS = {'slant': 5}
ANSWER = 48
TOL = 0.0001
VARIANTS = [{'slant': 4.242640687119286}]


def solve(slant=5):
    return 36 * sqrt(slant ** 2 - 9) / 3


def check(slant=5):
    h, n = sqrt((slant - 3) * (slant + 3)), 2000
    return sum((6 * (i + 0.5) / n) ** 2 * h / n for i in range(n))

